from pathlib import Path
from pypdf import PdfReader
from docx import Document


def load_txt(file_path):
    path = Path(file_path)

    return path.read_text(encoding="utf-8")


def load_pdf(file_path):
    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def load_docx(file_path):
    document = Document(file_path)

    text = ""

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    return text


def load_file(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    extension = path.suffix.lower()

    if extension == ".txt":
        return load_txt(path)

    elif extension == ".pdf":
        return load_pdf(path)

    elif extension == ".docx":
        return load_docx(path)

    else:
        raise ValueError("Unsupported file format. Use PDF, DOCX, or TXT.")