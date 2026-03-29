from pathlib import Path

from backend.core.prompts import build_auto_prompt, build_chat_prompt, build_docs_prompt
from backend.rag.retriever import retrieve_relevant_chunks

from backend.core.prompts import build_web_prompt
from backend.web.search import search_web
from backend.web.fetcher import fetch_page_text
from backend.web.parser import build_web_context


UPLOAD_DIR = Path("backend/db/uploads")


def build_web_mode_prompt(user_message: str, history: list[dict] | None = None) -> str:
    results = search_web(user_message, max_results=3)

    page_texts = []
    for result in results:
        try:
            page_texts.append(fetch_page_text(result["link"]))
        except Exception:
            page_texts.append("")

    web_context = build_web_context(results, page_texts)

    return build_web_prompt(
        user_message=user_message,
        web_context=web_context,
        history=history,
    )


def get_latest_uploaded_filename() -> str | None:
    files = [f for f in UPLOAD_DIR.iterdir() if f.is_file()]
    if not files:
        return None

    files.sort(key=lambda f: f.stat().st_mtime, reverse=True)
    return files[0].name


def get_retrieved_context(
    user_message: str,
    docs_only: bool = False,
) -> str:
    filename = get_latest_uploaded_filename() if docs_only else None

    chunks = retrieve_relevant_chunks(
        user_message,
        n_results=5,
        max_distance=1.2,
        filename=filename,
    )

    context = "\n\n".join(chunks).strip()
    return context


def build_chat_mode_prompt(user_message: str, history: list[dict] | None = None) -> str:
    return build_chat_prompt(user_message, history=history)


def build_docs_mode_prompt(user_message: str, history: list[dict] | None = None) -> str:
    context = get_retrieved_context(user_message, docs_only=True)

    return build_docs_prompt(
        user_message=user_message,
        context=context,
        history=history,
    )


def build_auto_mode_prompt(user_message: str, history: list[dict] | None = None) -> str:
    context = get_retrieved_context(user_message, docs_only=False)

    if not context:
        return build_chat_prompt(user_message, history=history)

    return build_auto_prompt(
        user_message=user_message,
        context=context,
        history=history,
    )