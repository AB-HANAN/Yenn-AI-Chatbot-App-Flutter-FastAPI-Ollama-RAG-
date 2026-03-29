import json
from collections.abc import AsyncGenerator

import httpx

from backend.core.config import DEFAULT_MODEL, OLLAMA_URL


async def stream_ollama_response(
    prompt: str,
    model: str | None = None,
) -> AsyncGenerator[str, None]:
    selected_model = model or DEFAULT_MODEL
    url = f"{OLLAMA_URL}/api/generate"

    payload = {
        "model": selected_model,
        "prompt": prompt,
        "stream": True,
        "options": {
            "temperature": 0.7,
        },
    }

    timeout = httpx.Timeout(300.0, connect=30.0)

    async with httpx.AsyncClient(timeout=timeout) as client:
        async with client.stream("POST", url, json=payload) as response:
            response.raise_for_status()

            async for line in response.aiter_lines():
                if not line:
                    continue

                data = json.loads(line)

                token = data.get("response", "")
                if token:
                    yield token

                if data.get("done", False):
                    break