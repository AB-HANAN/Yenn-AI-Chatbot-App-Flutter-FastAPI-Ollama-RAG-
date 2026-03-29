from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api.routes.chat import router as chat_router
from backend.api.routes.models import router as models_router

from backend.api.routes.documents import router as documents_router

app = FastAPI(title="MyAppChatBot Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)
app.include_router(models_router)
app.include_router(documents_router)


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "message": "Backend is running"
    }