from typing import List
from PyPDF2 import PdfReader


def extract_text_from_pdf(file_path: str) -> str:
    reader = PdfReader(file_path)
    text_blocks: List[str] = []
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text_blocks.append(page_text)
    return "\n".join(text_blocks)


def chunk_text(text: str, chunk_size: int, overlap: int) -> List[str]:
    chunks: List[str] = []
    start = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunks.append(text[start:end].strip())
        start += chunk_size - overlap
        if start < 0:
            start = 0
    return [chunk for chunk in chunks if chunk]
