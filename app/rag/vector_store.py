from typing import List
from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, PointStruct, VectorParams
from app.config import settings


class QdrantStore:
    def __init__(self) -> None:
        self.client = QdrantClient(
            host=settings.qdrant_host,
            port=settings.qdrant_port,
            check_compatibility=False,
        )
        self.collection_name = settings.qdrant_collection

    def _ensure_collection(self) -> None:
        collection_exists = True
        try:
            self.client.get_collection(collection_name=self.collection_name)
        except Exception:
            collection_exists = False

        if not collection_exists:
            self.client.recreate_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(size=384, distance=Distance.COSINE),
            )

    def index_chunks(self, points: List[PointStruct]) -> None:
        self.client.upsert(collection_name=self.collection_name, points=points)

    def delete_by_ids(self, point_ids: List[str]) -> None:
        if point_ids:
            self.client.delete(collection_name=self.collection_name, points=point_ids)

    def search(self, vector: list[float], top_k: int = 5):
        return self.client.search(collection_name=self.collection_name, query_vector=vector, limit=top_k)


vector_store: QdrantStore | None = None

def get_vector_store() -> QdrantStore:
    global vector_store
    if vector_store is None:
        vector_store = QdrantStore()
    return vector_store
