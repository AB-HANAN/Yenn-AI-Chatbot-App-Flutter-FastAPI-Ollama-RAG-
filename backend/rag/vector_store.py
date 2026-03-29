import chromadb

from backend.core.config import CHROMA_DIR

_client = None
_collection = None


def get_collection():
    global _client, _collection

    if _client is None:
        _client = chromadb.PersistentClient(path=str(CHROMA_DIR))

    if _collection is None:
        _collection = _client.get_or_create_collection(name="documents")

    return _collection


def add_document_chunks(filename: str, chunks: list[str], embeddings: list[list[float]]):
    collection = get_collection()

    ids = [f"{filename}-{i}" for i in range(len(chunks))]
    metadatas = [{"filename": filename, "chunk_index": i} for i in range(len(chunks))]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas,
    )


def delete_document_chunks(filename: str):
    collection = get_collection()

    try:
        collection.delete(where={"filename": filename})
    except Exception:
        pass


def search_similar_chunks(
    query_embedding: list[float],
    n_results: int = 5,
    filename: str | None = None,
):
    collection = get_collection()

    query_args = {
        "query_embeddings": [query_embedding],
        "n_results": n_results,
        "include": ["documents", "distances", "metadatas"],
    }

    if filename:
        query_args["where"] = {"filename": filename}

    results = collection.query(**query_args)

    return results