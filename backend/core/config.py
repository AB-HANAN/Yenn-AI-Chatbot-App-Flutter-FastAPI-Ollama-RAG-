from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "gemma3:12b")
API_KEY = os.getenv("API_KEY", "changeme123")
BOT_PERSONA = os.getenv("BOT_PERSONA", "anime_maid")

UPLOAD_DIR = BASE_DIR / os.getenv("UPLOAD_DIR", "db/uploads")
CHROMA_DIR = BASE_DIR / os.getenv("CHROMA_DIR", "db/chroma_store")

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
CHROMA_DIR.mkdir(parents=True, exist_ok=True)