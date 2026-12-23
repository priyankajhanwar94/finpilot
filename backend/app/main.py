
from fastapi import FastAPI
from app.schemas.transaction import (
    TransactionCreate,
    TransactionResponse
)
from app.api import transactions

app = FastAPI(
    title="FinPilot API",
    description="AI-powered Banking Investigation Assistant",
    version="1.0.0"
)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "FinPilot"
    }


@app.post(
    "/transactions/validate",
    response_model=TransactionResponse
)
def validate_transaction(
    transaction: TransactionCreate
):
    return TransactionResponse(
        transaction_id=transaction.transaction_id,
        amount=transaction.amount,
        currency=transaction.currency,
        status=transaction.status
    )

app.include_router(transactions.router)