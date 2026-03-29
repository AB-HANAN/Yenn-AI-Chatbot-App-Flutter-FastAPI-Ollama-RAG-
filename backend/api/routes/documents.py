from pathlib import Path
import shutil

from fastapi import APIRouter, File, HTTPException, UploadFile

from backend.documents.loader import load_text_from_file
from backend.documents.processor import process_document
from backend.rag.chunker import chunk_text
from backend.rag.embedder import embed_texts
from backend.rag.vector_store import add_document_chunks, delete_document_chunks

router = APIRouter(prefix="/documents", tags=["documents"])

UPLOAD_DIR = Path("backend/db/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename is missing.")

    filepath = UPLOAD_DIR / file.filename

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = process_document(filepath)

    full_text = load_text_from_file(filepath)
    chunks = chunk_text(full_text)

    delete_document_chunks(file.filename)

    if chunks:
        embeddings = embed_texts(chunks)
        add_document_chunks(file.filename, chunks, embeddings)

    return {
        "message": "File uploaded and indexed",
        "file": result,
        "chunks_indexed": len(chunks),
    }


@router.get("/")
async def list_documents():
    files = sorted(
        [f.name for f in UPLOAD_DIR.iterdir() if f.is_file()],
        key=str.lower,
    )
    return {"documents": files}


@router.delete("/{filename}")
async def delete_document(filename: str):
    filepath = UPLOAD_DIR / filename

    if filepath.exists():
        filepath.unlink()

    delete_document_chunks(filename)

    return {"deleted": filename}