from pypdf import PdfReader
from docx import Document
import os


def load_document_text(file_path: str) -> str:
    if file_path.lower().endswith(".pdf"):
        return _load_pdf(file_path)

    elif file_path.lower().endswith(".docx"):
        return _load_docx(file_path)

    else:
        raise ValueError("Unsupported file format")


def _load_pdf(file_path: str) -> str:
    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text


def _load_docx(file_path: str) -> str:
    doc = Document(file_path)
    text = ""

    for para in doc.paragraphs:
        text += para.text + "\n"

    return text
