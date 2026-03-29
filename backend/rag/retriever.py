from backend.rag.embedder import embed_query
from backend.rag.vector_store import search_similar_chunks


def retrieve_relevant_chunks(
    query: str,
    n_results: int = 11,
    max_distance: float = 1.2,
    filename: str | None = None,
) -> list[str]:
    query_embedding = embed_query(query)
    results = search_similar_chunks(
        query_embedding,
        n_results=n_results,
        filename=filename,
    )

    documents_groups = results.get("documents", [])
    distances_groups = results.get("distances", [])
    metadatas_groups = results.get("metadatas", [])

    if not documents_groups or not distances_groups:
        print("Retrieved chunks: []")
        return []

    documents = documents_groups[0]
    distances = distances_groups[0]
    metadatas = metadatas_groups[0] if metadatas_groups else []

    if not documents or not distances:
        print("Retrieved chunks: []")
        return []

    filtered_chunks = []

    for index, (doc, dist) in enumerate(zip(documents, distances)):
        if dist is not None and dist <= max_distance:
            filtered_chunks.append(doc)

            meta = metadatas[index] if index < len(metadatas) else {}
            print("MATCH:")
            print("distance =", dist)
            print("metadata =", meta)
            print("document =", doc)
            print("-" * 50)

    print("Retrieved chunks:", filtered_chunks)
    return filtered_chunks