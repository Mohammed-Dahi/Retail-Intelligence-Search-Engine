"""
Document Processor
------------------
Extracts text from PDF, DOCX, and TXT documents.
"""

from io import BytesIO
from pathlib import Path

from pypdf import PdfReader
from docx import Document


def extract_text(file, filename):
    """
    Extract text from an uploaded document.

    Supported formats:
    - PDF
    - DOCX
    - TXT

    Parameters:
        file: Uploaded file object or file bytes.
        filename: Original document filename.

    Returns:
        Extracted text as a string.
    """

    extension = Path(filename).suffix.lower()

    # Read uploaded file content
    if hasattr(file, "getvalue"):
        file_bytes = file.getvalue()
    elif isinstance(file, bytes):
        file_bytes = file
    else:
        raise TypeError("Unsupported file input.")

    text = ""

    # Extract PDF content
    if extension == ".pdf":

        reader = PdfReader(BytesIO(file_bytes))

        pages = []

        for page in reader.pages:
            page_text = page.extract_text() or ""
            pages.append(page_text)

        text = "\n".join(pages)

    # Extract DOCX content
    elif extension == ".docx":

        document = Document(BytesIO(file_bytes))

        paragraphs = [
            paragraph.text
            for paragraph in document.paragraphs
        ]

        text = "\n".join(paragraphs)

    # Extract TXT content
    elif extension == ".txt":

        try:
            text = file_bytes.decode("utf-8")
        except UnicodeDecodeError:
            text = file_bytes.decode("utf-8", errors="replace")

    else:
        raise ValueError(
            f"Unsupported file format: {extension}"
        )

    # Clean extracted text
    text = text.strip()

    if not text:
        raise ValueError(
            f"No readable text found in {filename}."
        )

    return text
