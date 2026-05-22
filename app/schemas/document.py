from datetime import datetime
from pydantic import BaseModel
from typing import List


class DocumentCreateResponse(BaseModel):
    id: int
    title: str
    filename: str
    uploaded_at: datetime

    class Config:
        from_attributes = True


class DocumentResponse(DocumentCreateResponse):
    content: str
    owner_id: int


class DocumentChunkResponse(BaseModel):
    id: int
    document_id: int
    chunk_text: str
    chunk_order: int

    class Config:
        from_attributes = True


class DocumentListResponse(BaseModel):
    documents: List[DocumentResponse]
