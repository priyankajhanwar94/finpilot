
from fastapi import FastAPI
from app.schemas.transaction import (
    TransactionCreate,
    TransactionResponse
)
from app.api import transactions, chat
from app.api.auth import router as auth_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="FinPilot API",
    description="AI-powered Banking Investigation Assistant",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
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
app.include_router(chat.router)
app.include_router(auth_router)