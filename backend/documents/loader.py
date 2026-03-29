from pathlib import Path
from pypdf import PdfReader
import docx


def load_text_from_file(filepath: Path) -> str:
    ext = filepath.suffix.lower()

    if ext == ".pdf":
        reader = PdfReader(filepath)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        return text

    elif ext == ".docx":
        doc = docx.Document(filepath)
        return "\n".join([p.text for p in doc.paragraphs])

    elif ext == ".txt":
        return filepath.read_text()

    else:
        raise ValueError("Unsupported file type")