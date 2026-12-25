
from fastapi import APIRouter,HTTPException
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.gemini_service import generate_response

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
def get_chat_response(request: ChatRequest):
    try:
        res = generate_response(request.message)
        return ChatResponse(response=res)
    except Exception:
        raise HTTPException(status_code=502, detail="AI service is temporarily unavailable")
