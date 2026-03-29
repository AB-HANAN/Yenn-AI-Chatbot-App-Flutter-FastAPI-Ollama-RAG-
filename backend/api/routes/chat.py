from fastapi import APIRouter
from pydantic import BaseModel
from sse_starlette.sse import EventSourceResponse

from backend.core.ollama_client import stream_ollama_response
from backend.core.streaming import sse_message_generator
from backend.rag.pipeline import (
    build_auto_mode_prompt,
    build_chat_mode_prompt,
    build_docs_mode_prompt,
    build_web_mode_prompt,
)

router = APIRouter()


class HistoryMessage(BaseModel):
    role: str
    text: str


class ChatRequest(BaseModel):
    message: str
    model: str | None = None
    mode: str = "auto"
    history: list[HistoryMessage] = []


@router.post("/chat")
async def chat(request: ChatRequest):
    history = [{"role": item.role, "text": item.text} for item in request.history]

    if request.mode == "chat":
        prompt = build_chat_mode_prompt(
            request.message,
            history=history,
        )
    elif request.mode == "docs":
        prompt = build_docs_mode_prompt(
            request.message,
            history=history,
        )
    elif request.mode == "web":
        prompt = build_web_mode_prompt(
            request.message,
            history=history,
        )
    else:
        prompt = build_auto_mode_prompt(
            request.message,
            history=history,
        )

    token_generator = stream_ollama_response(prompt=prompt, model=request.model)
    return EventSourceResponse(sse_message_generator(token_generator))