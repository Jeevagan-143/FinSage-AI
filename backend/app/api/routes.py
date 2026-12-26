
from fastapi import APIRouter, HTTPException

from app.models import ChatRequest
from app.services.rag_engine import answer_question

router = APIRouter()


@router.post("/chat")
def chat(request: ChatRequest):
    try:
        return answer_question(
            request.question,
            request.session_id
        )
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
