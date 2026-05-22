from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.rag import RAGIndexRequest, RAGSearchRequest, RAGSearchResponse, RAGSearchResult, RAGContextResponse
from app.services.rag_service import index_document, remove_document_from_rag, search_rag, get_document_context
from app.utils.dependencies import get_current_user, require_roles

router = APIRouter()

@router.post("/index-document")
def index_document_endpoint(
    payload: RAGIndexRequest,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "uploader")),
):
    try:
        return index_document(db, payload.document_id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc))

@router.delete("/remove-document/{document_id}")
def remove_document_endpoint(
    document_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "uploader")),
):
    try:
        return remove_document_from_rag(db, document_id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc))

@router.post("/search", response_model=RAGSearchResponse)
def rag_search(
    payload: RAGSearchRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    results = search_rag(db, payload.query, payload.top_k)
    return {"query": payload.query, "results": results}

@router.get("/context/{document_id}", response_model=RAGContextResponse)
def rag_context(
    document_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return {"document_id": document_id, "chunks": get_document_context(db, document_id)}
