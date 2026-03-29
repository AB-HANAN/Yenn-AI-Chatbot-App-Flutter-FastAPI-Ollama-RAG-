def build_web_context(results: list[dict], page_texts: list[str]) -> str:
    sections = []

    for i, (result, text) in enumerate(zip(results, page_texts), start=1):
        sections.append(
            f"""Source {i}
Title: {result['title']}
Link: {result['link']}
Snippet: {result['snippet']}
Content:
{text}
"""
        )

    return "\n\n".join(sections).strip()