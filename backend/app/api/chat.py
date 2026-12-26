
from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas.chat import ChatRequest, ChatResponse
from app.database.connection import get_db
from app.services.gemini_service import (
    generate_response,
    generate_final_response
)
from app.services.transaction_tools import get_transactions

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def get_chat_response(
    request: ChatRequest,
    db: Session = Depends(get_db)
):
    try:
        # Stage 1: Ask Gemini to understand the request.
        response = generate_response(request.message)
        if response is None:
            raise HTTPException(
                status_code=502,
                detail="Gemini returned an empty response"
            )
        # If Gemini doesn't request a tool, return its normal answer.
        function_calls = response.function_calls

        if not function_calls:
            return ChatResponse(response=response.text)

        # Stage 2: Read Gemini's requested function.
        function_call = function_calls[0]

        if function_call.name != "get_transactions":
            raise HTTPException(
                status_code=400,
                detail="Unsupported function requested"
            )

        arguments = dict(function_call.args or {})

        # Stage 3: FastAPI executes the Python function.
        records = get_transactions(
            db=db,
            **arguments
        )

        # Convert database records into JSON-compatible data.
        tool_result = [
            {
                "transaction_id": record.transaction_id,
                "account_id": record.account_id,
                "amount": str(record.amount),
                "currency": record.currency,
                "status": record.status,
                "payment_type": record.payment_type,
                "created_at": (
                    record.created_at.isoformat()
                    if record.created_at else None
                )
            }
            for record in records
        ]

        # Stage 4: Send database results back to Gemini.
        final_answer = generate_final_response(
            request.message,
            response,
            function_call.name,
            tool_result
        )

        return ChatResponse(response=final_answer)

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=502,
            detail="Unable to process the AI request"
        )
