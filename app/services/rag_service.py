import uuid
from sqlalchemy.orm import Session
from qdrant_client.http.models import PointStruct
from app.embeddings.encoder import embedding_model
from app.rag.vector_store import get_vector_store
from app.models.document import DocumentChunk
from app.services.document_service import get_document_chunks, get_pending_chunks


def index_document(db: Session, document_id: int) -> dict:
    chunks = get_document_chunks(db, document_id)
    if not chunks:
        raise ValueError("Document chunks not found")

    points = []
    for chunk in chunks:
        vector = embedding_model.embed_text(chunk.chunk_text)
        point_id = chunk.qdrant_point_id or str(uuid.uuid4())
        points.append(
            PointStruct(
                id=point_id,
                vector=vector,
                payload={
                    "document_id": chunk.document_id,
                    "chunk_id": chunk.id,
                    "text": chunk.chunk_text,
                },
            )
        )
        chunk.qdrant_point_id = point_id

    get_vector_store().index_chunks(points)
    db.commit()
    return {"indexed_chunks": len(points)}


def remove_document_from_rag(db: Session, document_id: int) -> dict:
    chunks = get_document_chunks(db, document_id)
    point_ids = [chunk.qdrant_point_id for chunk in chunks if chunk.qdrant_point_id]
    get_vector_store().delete_by_ids(point_ids)
    for chunk in chunks:
        chunk.qdrant_point_id = None
    db.commit()
    return {"removed_points": len(point_ids)}


def search_rag(db: Session, query: str, top_k: int = 5) -> list[dict]:
    query_vector = embedding_model.embed_text(query)
    results = get_vector_store().search(query_vector, top_k=top_k)
    items = [
        {
            "chunk_id": hit.payload["chunk_id"],
            "document_id": hit.payload["document_id"],
            "score": float(hit.score or 0.0),
        }
        for hit in results
    ]
    return annotate_chunks_with_text(db, items)


def annotate_chunks_with_text(db: Session, results: list[dict]) -> list[dict]:
    chunk_map = {chunk.id: chunk for chunk in db.query(DocumentChunk).filter(DocumentChunk.id.in_([item["chunk_id"] for item in results])).all()}
    enriched = []
    for item in results:
        chunk = chunk_map.get(item["chunk_id"])
        if chunk:
            enriched.append({**item, "text": chunk.chunk_text})
    return enriched


def get_document_context(db: Session, document_id: int) -> list[dict]:
    chunks = get_document_chunks(db, document_id)
    return [
        {"chunk_id": chunk.id, "document_id": chunk.document_id, "score": 1.0, "text": chunk.chunk_text}
        for chunk in chunks
    ]
