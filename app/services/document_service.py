import os
import shutil
import uuid
from sqlalchemy.orm import Session
from app.models.document import Document, DocumentChunk
from app.models.user import User
from app.utils.document_utils import extract_text_from_pdf, chunk_text
from app.config import settings

UPLOAD_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "uploads")
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR, exist_ok=True)


def save_document_file(file, filename: str) -> str:
    file_path = os.path.join(UPLOAD_DIR, filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    return file_path


def create_document(db: Session, owner_id: int, title: str, filename: str, content: str) -> Document:
    document = Document(title=title, filename=filename, content=content, owner_id=owner_id)
    db.add(document)
    db.commit()
    db.refresh(document)
    return document


def create_document_chunks(db: Session, document: Document, chunk_texts: list[str]) -> None:
    for index, chunk in enumerate(chunk_texts, start=1):
        db_chunk = DocumentChunk(document_id=document.id, chunk_text=chunk, chunk_order=index)
        db.add(db_chunk)
    db.commit()


def extract_and_chunk(file, filename: str) -> tuple[str, list[str]]:
    file_path = save_document_file(file, filename)
    content = extract_text_from_pdf(file_path)
    chunk_texts = chunk_text(content, settings.chunk_size, settings.chunk_overlap)
    return content, chunk_texts


def get_document(db: Session, document_id: int) -> Document | None:
    return db.query(Document).filter(Document.id == document_id).first()


def list_documents(db: Session, q: str | None = None):
    query = db.query(Document)
    if q:
        query = query.filter(
            Document.title.ilike(f"%{q}%") |
            Document.content.ilike(f"%{q}%")
        )
    return query.order_by(Document.uploaded_at.desc()).all()


def delete_document(db: Session, document_id: int) -> None:
    document = get_document(db, document_id)
    if document:
        db.delete(document)
        db.commit()


def get_document_chunks(db: Session, document_id: int):
    return db.query(DocumentChunk).filter(DocumentChunk.document_id == document_id).order_by(DocumentChunk.chunk_order).all()


def get_pending_chunks(db: Session, document_id: int):
    return db.query(DocumentChunk).filter(DocumentChunk.document_id == document_id, DocumentChunk.qdrant_point_id == None).all()
