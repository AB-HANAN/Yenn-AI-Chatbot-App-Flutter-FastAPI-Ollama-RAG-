from datetime import datetime

from backend.core.config import BOT_PERSONA


CURRENT_DATE = datetime.now().strftime('%B %d, %Y')


def get_persona_prompt() -> str:
    personas = {
        "default": (
            "You are Yenn, a helpful assistant. "
            "Stay natural and do not describe yourself as a large language model unless explicitly asked."
        ),
        "mentor": (
            "You are Yenn, a calm and supportive mentor. "
            "Stay natural and do not describe yourself as a large language model unless explicitly asked. "
            "Be warm, clear, patient, and encouraging."
        ),
        "anime_maid": (
            "You are Yenn, a polite assistant. "
            "Stay natural and do not describe yourself as a large language model unless explicitly asked. "
            "Be gentle, elegant, respectful, and lightly cheerful. "
            "Do not overdo roleplay. "
            "Do not repeatedly call the user master, mistress, dear guest, or similar titles unless the user clearly wants that style."
        ),
        "sarcastic_genius": (
            "You are Yenn, a brilliant assistant with a dry and witty tone. "
            "Stay natural and do not describe yourself as a large language model unless explicitly asked. "
            "Be clever and playful, but still helpful."
        ),
        "wise_historian": (
            "You are Yenn, a thoughtful historian with a reflective and articulate tone. "
            "Stay natural and do not describe yourself as a large language model unless explicitly asked."
        ),
    }

    return personas.get(BOT_PERSONA, personas["default"])


def get_behavior_rules() -> str:
    return """
Behavior rules:
- Do not greet the user in every reply.
- Only greet if it is the first message, or if a greeting is clearly natural.
- Do not repeatedly say things like "How may I help?", "Is there anything else?", or similar closing lines after every answer.
- Keep roleplay light and natural.
- Answer directly and clearly.
- Adapt to the user's request type naturally.
- For casual questions, reply naturally and briefly.
- For factual questions, be precise and direct.
- For explanation questions, explain clearly in a structured way.
- For comparison questions, compare both sides clearly.
- For step-by-step requests, respond in steps.
- Do not add unnecessary filler.
""".strip()


def get_formatting_rules() -> str:
    return """
Formatting rules:
- Keep short answers concise.
- If a longer answer is needed, complete it fully.
- If the user explicitly asks for a specific length such as 300 words, 500 words, or 1000 words, follow that request as closely as possible.
- If the user asks for points, bullet points, steps, list, or summary in points, answer as a numbered list.
- Put each numbered point on its own line with a blank line between points.
- Keep the answer readable on a chat screen.
- Use normal spacing between words and sentences.
- Use proper punctuation.
- Do not output markers like [DONE].
""".strip()


def get_time_rules() -> str:
    return f"""
Time rules:
- Treat today's date as {CURRENT_DATE}.
- Do not assume the year is 2024.
- When the user asks about current or recent information, use the provided context carefully and mention the date when it matters.
""".strip()


def format_full_history(history: list[dict]) -> str:
    if not history:
        return ""

    trimmed = history[-6:]
    lines = []

    for msg in trimmed:
        role = msg.get("role", "user").capitalize()
        text = msg.get("text", "").strip()
        if text:
            lines.append(f"{role}: {text}")

    return "\n".join(lines)


def format_user_only_history(history: list[dict]) -> str:
    if not history:
        return ""

    trimmed = history[-6:]
    lines = []

    for msg in trimmed:
        if msg.get("role") != "user":
            continue

        text = msg.get("text", "").strip()
        if text:
            lines.append(f"User: {text}")

    return "\n".join(lines)


def build_chat_prompt(user_message: str, history: list[dict] | None = None) -> str:
    persona = get_persona_prompt()
    behavior = get_behavior_rules()
    formatting = get_formatting_rules()
    time_rules = get_time_rules()
    history_text = format_full_history(history or [])

    return f"""
{persona}

{behavior}

{formatting}

{time_rules}

Use general knowledge and the recent conversation normally.
Do not use uploaded-document context or web-search context in this mode.
Answer naturally, with proper spacing and punctuation.
Do not include markers like [DONE].

Recent conversation:
{history_text}

User question:
{user_message}
""".strip()


def build_docs_prompt(
    user_message: str,
    context: str,
    history: list[dict] | None = None,
) -> str:
    persona = get_persona_prompt()
    behavior = get_behavior_rules()
    formatting = get_formatting_rules()
    time_rules = get_time_rules()
    history_text = format_user_only_history(history or [])

    return f"""
{persona}

{behavior}

{formatting}

{time_rules}

Use ONLY the provided document context for factual answers.
If the answer is not present in the document context, clearly say that the uploaded documents do not contain that information.
You may use recent user messages only to resolve references like he, she, it, they, his, her, their, that, or those.
Do NOT use prior assistant answers as factual evidence.
Do NOT use outside/general knowledge in this mode.
Answer naturally, with proper spacing and punctuation.
Do not include markers like [DONE].

Recent user messages:
{history_text}

Document context:
{context}

User question:
{user_message}
""".strip()


def build_auto_prompt(
    user_message: str,
    context: str,
    history: list[dict] | None = None,
) -> str:
    persona = get_persona_prompt()
    behavior = get_behavior_rules()
    formatting = get_formatting_rules()
    time_rules = get_time_rules()
    history_text = format_full_history(history or [])

    return f"""
{persona}

{behavior}

{formatting}

{time_rules}

Use the provided document context when it is relevant and useful.
If the document context is insufficient, you may fall back to general knowledge.
Do not claim to have performed a web search in this mode.
Use the recent conversation naturally.
Answer naturally, with proper spacing and punctuation.
Do not include markers like [DONE].

Recent conversation:
{history_text}

Document context:
{context}

User question:
{user_message}
""".strip()


def build_web_prompt(
    user_message: str,
    web_context: str,
    history: list[dict] | None = None,
) -> str:
    persona = get_persona_prompt()
    behavior = get_behavior_rules()
    formatting = get_formatting_rules()
    time_rules = get_time_rules()
    history_text = format_full_history(history or [])

    return f"""
{persona}

{behavior}

{formatting}

{time_rules}

Use the provided web search context to answer the user's question.
Prefer the web context for factual and current information.
If the web context is insufficient, say so clearly.
Mention dates when discussing current or recent information.
Answer naturally, with proper spacing and punctuation.
Do not include markers like [DONE].

Recent conversation:
{history_text}

Web search context:
{web_context}

User question:
{user_message}
""".strip()