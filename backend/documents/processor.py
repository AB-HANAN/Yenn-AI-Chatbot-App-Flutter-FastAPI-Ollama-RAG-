from pathlib import Path

from backend.documents.loader import load_text_from_file


def process_document(filepath: Path):
    text = load_text_from_file(filepath)

    return {
        "filename": filepath.name,
        "length": len(text),
        "preview": text[:500]
    }