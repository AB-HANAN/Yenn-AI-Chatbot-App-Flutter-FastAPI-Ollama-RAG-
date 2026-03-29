from collections.abc import AsyncGenerator


async def sse_message_generator(token_generator: AsyncGenerator[str, None]):
    async for token in token_generator:
        yield {
            "event": "token",
            "data": token,
        }

    yield {
        "event": "done",
        "data": "[DONE]",
    }