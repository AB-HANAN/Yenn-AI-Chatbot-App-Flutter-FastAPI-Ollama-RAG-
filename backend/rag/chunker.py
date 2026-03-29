import re


def _split_long_paragraph(paragraph: str, chunk_size: int, overlap: int) -> list[str]:
    text = re.sub(r"\s+", " ", paragraph).strip()

    if not text:
        return []

    if len(text) <= chunk_size:
        return [text]

    sentences = re.split(r"(?<=[.!?])\s+", text)
    chunks = []
    current = ""

    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue

        if len(sentence) > chunk_size:
            words = sentence.split()
            temp = ""

            for word in words:
                candidate = f"{temp} {word}".strip()
                if len(candidate) <= chunk_size:
                    temp = candidate
                else:
                    if temp:
                        chunks.append(temp)
                    temp = word

            if temp:
                chunks.append(temp)

            current = ""
            continue

        candidate = f"{current} {sentence}".strip()

        if len(candidate) <= chunk_size:
            current = candidate
        else:
            if current:
                chunks.append(current)

                if overlap > 0:
                    overlap_text = current[-overlap:].strip()
                    candidate_with_overlap = f"{overlap_text} {sentence}".strip()

                    if len(candidate_with_overlap) <= chunk_size:
                        current = candidate_with_overlap
                    else:
                        current = sentence
                else:
                    current = sentence
            else:
                current = sentence

    if current:
        chunks.append(current)

    return chunks


def chunk_text(text: str, chunk_size: int = 800, overlap: int = 120) -> list[str]:
    text = text.strip()

    if not text:
        return []

    paragraphs = [p.strip() for p in text.split("\n") if p.strip()]
    chunks = []
    current_chunk = ""

    for paragraph in paragraphs:
        normalized_paragraph = re.sub(r"\s+", " ", paragraph).strip()

        if not normalized_paragraph:
            continue

        candidate = (
            f"{current_chunk}\n{normalized_paragraph}".strip()
            if current_chunk
            else normalized_paragraph
        )

        if len(candidate) <= chunk_size:
            current_chunk = candidate
            continue

        if current_chunk:
            chunks.append(current_chunk)

        if len(normalized_paragraph) <= chunk_size:
            current_chunk = normalized_paragraph
            continue

        long_parts = _split_long_paragraph(
            normalized_paragraph,
            chunk_size=chunk_size,
            overlap=overlap,
        )

        chunks.extend(long_parts[:-1])
        current_chunk = long_parts[-1] if long_parts else ""

    if current_chunk:
        chunks.append(current_chunk)

    return chunks