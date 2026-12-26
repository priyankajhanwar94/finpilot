from decimal import Decimal

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.transaction import Transaction


def get_transactions(
    db: Session,
    status: str | None = None,
    min_amount: Decimal | None = None,
    limit: int = 20
):
    if limit < 1 or limit > 100:
        raise ValueError("limit must be between 1 and 100")

    query = db.query(Transaction)

    if status:
        query = query.filter(Transaction.status == status)

    if min_amount is not None:
        query = query.filter(Transaction.amount >= min_amount)

    query = query.limit(limit)

    return query.all()

def get_pending_transactions(
    db: Session,
    min_amount: Decimal | None = None,
    limit: int = 20
):
    return get_transactions(
        db=db,
        status="PENDING",
        min_amount=min_amount,
        limit=limit
    )

def get_transaction_summary(db:Session):
    query = (
        db.query(
            Transaction.status,
            func.count(Transaction.id),
            func.sum(Transaction.amount)
        )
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

def get_transaction_history(db: Session, account_id: str):
    query = (
        db.query(Transaction)
        .filter(Transaction.account_id == account_id)
        .order_by(Transaction.created_at.desc())
    )
    return query.all()

def search_banking_policies():
    pass