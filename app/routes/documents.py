from fastapi import APIRouter, Depends, File, UploadFile, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.services.document_service import (
    extract_and_chunk,
    create_document,
    list_documents,
    get_document,
    delete_document,
    create_document_chunks,
)
from app.schemas.document import DocumentCreateResponse, DocumentResponse
from app.utils.dependencies import get_current_user, require_roles
from app.models.document import Document

router = APIRouter()

@router.post("/upload", response_model=DocumentCreateResponse)
def upload_document(
    title: str = Query(..., min_length=3),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "uploader")),
):
    if file.content_type not in ["application/pdf"]:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Only PDF files are supported")
    try:
        content, chunks = extract_and_chunk(file, file.filename)
        document = create_document(db, current_user.id, title, file.filename, content)
        create_document_chunks(db, document, chunks)
        return document
    except Exception as exc:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(exc))

@router.get("/", response_model=List[DocumentResponse])
def list_all_documents(
    q: str | None = Query(None, description="Search query for title or content"),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    documents = list_documents(db, q)
    return documents

@router.get("/search", response_model=List[DocumentResponse])
def search_documents(
    query: str = Query(..., description="Text search for documents"),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    documents = list_documents(db, query)
    return documents

@router.get("/{document_id}", response_model=DocumentResponse)
def get_document_by_id(
    document_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    document = get_document(db, document_id)
    if not document:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Document not found")
    return document

@router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_document(
    document_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "uploader")),
):
    document = get_document(db, document_id)
    if not document:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Document not found")
    delete_document(db, document_id)
    return None
