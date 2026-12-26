from decimal import Decimal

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