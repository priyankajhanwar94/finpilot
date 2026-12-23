
from decimal import Decimal
from pydantic import BaseModel, Field


class TransactionCreate(BaseModel):
    transaction_id: str = Field(min_length=3)
    account_id: str
    amount: Decimal = Field(gt=0)
    currency: str = "INR"
    status: str = "PENDING"
    payment_type: str


class TransactionResponse(BaseModel):
    transaction_id: str
    amount: Decimal
    currency: str
    status: str
