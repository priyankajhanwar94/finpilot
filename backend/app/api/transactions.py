from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models.transaction import Transaction
from app.core.dependencies import get_current_user
from app.models.user import User

router = APIRouter()

@router.get("/transactions")
def get_transactions(  status: str | None = None,
    min_amount: Decimal | None = None,
    payment_type: str | None = None, 
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    sort_by:str = "created_at", sort_order:str = "desc",db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    allowedOptions= ["amount","created_at","status"]
    sortByMapper={
        "amount": Transaction.amount,
        "created_at": Transaction.created_at,
        "status": Transaction.status
    }
    
    query = select(Transaction).where(
                Transaction.owner_id == current_user.id
            )

    if status:
        query = query.where(Transaction.status == status)
    if min_amount is not None:
        query = query.where(Transaction.amount >= min_amount)
    if payment_type:
        query = query.where(Transaction.payment_type==payment_type)
    
    if sort_by in allowedOptions:
        sort_column = sortByMapper[sort_by]

        if sort_order == "asc":
            query= query.order_by(sort_column.asc())
        elif sort_order == "desc":
            query = query.order_by(sort_column.desc())
        else:
            raise HTTPException(status_code=400, detail="Invalid sort order")
    else:
        raise HTTPException(status_code=400, detail="Invalid sort field")
    # Pagination
    query = query.limit(limit)
    query = query.offset(offset)

    result = db.execute(query)
    records = result.scalars().all()
    return records

@router.get("/transactions/{transaction_id}")
def get_transaction(transaction_id: str,
                    db: Session = Depends(get_db),
                    current_user: User = Depends(get_current_user)):
    query = select(Transaction).where(
                Transaction.transaction_id == transaction_id,
                Transaction.owner_id == current_user.id
            )
    record = db.execute(query).scalar_one_or_none()

    if record is not None:
        return record
    else:
        raise HTTPException(
            status_code=404,
            detail="Transaction not found"
        )
