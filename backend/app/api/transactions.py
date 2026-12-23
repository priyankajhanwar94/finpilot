from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models.transaction import Transaction

router = APIRouter()

@router.get("/transactions")
def get_transactions(  status: str | None = None,
    min_amount: Decimal | None = None,
    payment_type: str | None = None, 
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    sort_by:str = "created_at", sort_order:str = "desc",db: Session = Depends(get_db)):
    allowedOptions= ["amount","created_at","status"]
    sortByMapper={
        "amount": Transaction.amount,
        "created_at": Transaction.created_at,
        "status": Transaction.status
    }
    query = select(Transaction)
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
            raise HTTPException(status_code=400, detail="Invalid sort field")
    else:
        raise HTTPException(status_code=400, detail="Invalid sort order")
    # Pagination
    query = query.limit(limit)
    query = query.offset(offset)

    result = db.execute(query)
    records = result.scalars().all()
    return records

@router.get("/transactions/{transaction_id}")
def get_transaction(transaction_id: str | None = None,db: Session = Depends(get_db)):
    query = select(Transaction)
    query = query.where(Transaction.transaction_id==transaction_id)
    result = db.execute(query)
    records = result.scalars().first()
    if records is not None:
        return records
    else:
        raise HTTPException(
            status_code=404,
            detail="No record found"
        )
