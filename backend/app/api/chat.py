from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas.chat import ChatRequest, ChatResponse
from app.database.connection import get_db

from app.services.gemini_service import (
    generate_response,
    generate_final_response
)

from app.services.transaction_tools import (
    get_transactions,
    get_pending_transactions,
    get_transaction_summary,
    get_transaction_history,
    investigate_delayed_payments,
    search_banking_policies
)
from decimal import Decimal
from app.core.dependencies import get_current_user
from app.models.user import User
import traceback

router = APIRouter()


def serialize_transactions(records):
    return [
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


@router.post("/chat", response_model=ChatResponse)
def get_chat_response(
    request: ChatRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        response = generate_response(request.message)

        if not response:
            raise HTTPException(
                status_code=502,
                detail="Gemini returned an empty response"
            )

        function_calls = response.function_calls

        # Gemini may respond directly without requesting a tool.
        if not function_calls:
            return ChatResponse(response=response.text)

        # For now, execute one function call per request.
        function_call = function_calls[0]

        arguments = dict(function_call.args or {})
        function_name = function_call.name

        # Never trust owner_id supplied by Gemini.
        arguments.pop("owner_id", None)

        # Backend-controlled function execution.
        if function_name == "get_transactions":
            records = get_transactions(db=db, owner_id=current_user.id, **arguments)
            tool_result = serialize_transactions(records)

        elif function_name == "get_pending_transactions":
            records = get_pending_transactions(db=db, owner_id=current_user.id, **arguments)
            tool_result = serialize_transactions(records)

        elif function_name == "get_transaction_summary":
            tool_result = get_transaction_summary(db=db, owner_id=current_user.id)

        elif function_name == "get_transaction_history":
            records = get_transaction_history(db=db, owner_id=current_user.id, **arguments)
            tool_result = serialize_transactions(records)

        elif function_name == "investigate_delayed_payments":
            if "min_amount" in arguments:
                arguments["min_amount"] = Decimal(
                    str(arguments["min_amount"])
                )
            tool_result = investigate_delayed_payments(db=db, owner_id=current_user.id, **arguments)

        elif function_name == "search_banking_policies":
            tool_result = search_banking_policies(**arguments)

        else:
            raise HTTPException(
                status_code=400,
                detail="Unsupported function requested"
            )

        final_answer = generate_final_response(
            request.message,
            response,
            function_name,
            tool_result
        )

        return ChatResponse(response=final_answer)

    except HTTPException:
        raise

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(
            status_code=502,
            detail=str(e)
        )