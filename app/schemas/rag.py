from pydantic import BaseModel
from typing import List


class RAGIndexRequest(BaseModel):
    document_id: int


class RAGSearchRequest(BaseModel):
    query: str
    top_k: int = 5


class RAGSearchResult(BaseModel):
    chunk_id: int
    document_id: int
    text: str
    score: float


class RAGSearchResponse(BaseModel):
    query: str
    results: List[RAGSearchResult]


class RAGContextResponse(BaseModel):
    document_id: int
    chunks: List[RAGSearchResult]
