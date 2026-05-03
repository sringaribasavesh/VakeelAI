"""
pdf_parser.py
Extract raw text (page-by-page) from PDF and DOCX files.
"""
import os


def extract_text_from_pdf(file_path: str) -> list[dict]:
    """
    Returns a list of dicts: [{"page": 1, "text": "..."},  ...]
    Uses PyMuPDF (fitz) for best accuracy.
    """
    try:
        import fitz  # PyMuPDF
    except ImportError:
        raise ImportError("Install PyMuPDF: pip install pymupdf")

    pages = []
    doc = fitz.open(file_path)
    for i, page in enumerate(doc, start=1):
        text = page.get_text("text").strip()
        if text:
            pages.append({"page": i, "text": text})
    doc.close()
    return pages


def extract_text_from_docx(file_path: str) -> list[dict]:
    """
    Returns a list of dicts: [{"page": 1, "text": "..."}]
    DOCX has no native page info, so all text is returned as page 1.
    """
    try:
        from docx import Document
    except ImportError:
        raise ImportError("Install python-docx: pip install python-docx")

    doc = Document(file_path)
    full_text = "\n".join(
        para.text.strip() for para in doc.paragraphs if para.text.strip()
    )
    return [{"page": 1, "text": full_text}]


def extract_text(file_path: str) -> list[dict]:
    """Auto-detect file type and extract text."""
    ext = os.path.splitext(file_path)[1].lower()
    if ext == ".pdf":
        return extract_text_from_pdf(file_path)
    elif ext in (".docx", ".doc"):
        return extract_text_from_docx(file_path)
    else:
        raise ValueError(f"Unsupported file type: {ext}")
