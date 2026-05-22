from sentence_transformers import SentenceTransformer
from app.config import settings


class EmbeddingModel:
    def __init__(self) -> None:
        self._model: SentenceTransformer | None = None

    def _load_model(self) -> SentenceTransformer:
        if self._model is None:
            self._model = SentenceTransformer(settings.embeddings_model_name)
        return self._model

    def embed(self, texts: list[str]) -> list[list[float]]:
        model = self._load_model()
        return model.encode(texts, normalize_embeddings=True).tolist()

    def embed_text(self, text: str) -> list[float]:
        model = self._load_model()
        return model.encode([text], normalize_embeddings=True)[0].tolist()


embedding_model = EmbeddingModel()
