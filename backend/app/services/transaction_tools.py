
from datetime import datetime, timedelta, timezone
from decimal import Decimal

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.transaction import Transaction
from app.services.citation_service import build_evidence
from app.services.hybrid_search import hybrid_search
from app.services.reranker import rerank_results


def get_transactions(
    db: Session,
    owner_id: int,
    status: str | None = None,
    min_amount: Decimal | None = None,
    limit: int = 20,
):
    if limit < 1 or limit > 100:
        raise ValueError("limit must be between 1 and 100")

    query = db.query(Transaction).filter(
                Transaction.owner_id == owner_id
            )

    if status:
        query = query.filter(Transaction.status == status)

    if min_amount is not None:
        query = query.filter(Transaction.amount >= min_amount)

    return query.limit(limit).all()


def get_pending_transactions(
    db: Session,
    owner_id:int,
    min_amount: Decimal | None = None,
    limit: int = 20
):
    return get_transactions(
        db=db,
        owner_id=owner_id,
        status="PENDING",
        min_amount=min_amount,
        limit=limit
    )


def get_transaction_summary(db: Session, owner_id: int):
    query = (
        db.query(
            Transaction.status,
            func.count(Transaction.id),
            func.sum(Transaction.amount)
        ).filter(Transaction.owner_id == owner_id)
        .group_by(Transaction.status)
    )

    records = query.all()
    result = {}

    for status, count, total_amount in records:
        result[status] = {
            "count": count,
            "total_amount": str(total_amount or 0)
        }

    return result


def get_transaction_history(db: Session, account_id: str, owner_id:int):
    return (
        db.query(Transaction)
        .filter(Transaction.account_id == account_id, Transaction.owner_id == owner_id)
        .order_by(Transaction.created_at.desc())
        .all()
    )


def investigate_delayed_payments(
    db: Session,
    owner_id: int,
    min_amount: Decimal = Decimal("500000"),
    hours_pending: int = 48,
    limit: int = 20
):
    if min_amount < 0:
        raise ValueError("min_amount cannot be negative")

    if hours_pending < 1:
        raise ValueError("hours_pending must be at least 1")

    if limit < 1 or limit > 100:
        raise ValueError("limit must be between 1 and 100")

    now = datetime.now(timezone.utc)
    cutoff_time = now - timedelta(hours=hours_pending)

    query = db.query(Transaction).filter(
        Transaction.status == "PENDING",
        Transaction.amount >= min_amount,
        Transaction.created_at < cutoff_time,
        Transaction.owner_id == owner_id
    )

    # Aggregate across ALL matching transactions
    total_count = query.count()

    total_amount = query.with_entities(
        func.sum(Transaction.amount)
    ).scalar()

    # Retrieve only the oldest matching transactions
    records = (
        query
        .order_by(Transaction.created_at.asc())
        .limit(limit)
        .all()
    )

    transactions = []

    for record in records:
        age_hours = (
            (now - record.created_at).total_seconds() / 3600
            if record.created_at else None
        )

        transactions.append({
            "transaction_id": record.transaction_id,
            "account_id": record.account_id,
            "amount": str(record.amount or 0),
            "currency": record.currency,
            "payment_type": record.payment_type,
            "created_at": (
                record.created_at.isoformat()
                if record.created_at else None
            ),
            "age_hours": round(age_hours, 2) if age_hours is not None else None
        })

    return {
        "criteria": {
            "status": "PENDING",
            "min_amount": str(min_amount),
            "hours_pending": hours_pending
        },
        "total_count": total_count,
        "total_amount": str(total_amount or 0),
        "displayed_count": len(transactions),
        "transactions": transactions
    }


def search_banking_policies(question: str):
    results = hybrid_search(question)
    results = rerank_results(question,results)
    results = build_evidence(results)
    return results
