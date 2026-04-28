"""问答路由。"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from rag.engine import RAGEngine

router = APIRouter(prefix="/chat", tags=["chat"])


class ChatRequest(BaseModel):
    """问答请求模型。"""
    question: str
    conversation_id: str | None = None


class ChatResponse(BaseModel):
    """问答响应模型。"""
    answer: str
    sources: list[str]
    conversation_id: str


@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """发起智能问答。"""
    engine = RAGEngine()
    result = await engine.query(request.question)
    return ChatResponse(
        answer=result["answer"],
        sources=result.get("sources", []),
        conversation_id=request.conversation_id or "conv_001",
    )
