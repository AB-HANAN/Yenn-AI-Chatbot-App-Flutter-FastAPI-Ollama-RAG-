from fastapi import APIRouter

from backend.core.config import DEFAULT_MODEL

router = APIRouter()


@router.get("/models")
async def get_models():
    return {
        "default_model": DEFAULT_MODEL,
        "status": "ok",
    }