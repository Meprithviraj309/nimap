from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    database_url: str = Field("sqlite:///./data/app.db", env="DATABASE_URL")
    jwt_secret: str = Field("supersecretjwtkey", env="JWT_SECRET")
    jwt_algorithm: str = Field("HS256", env="JWT_ALGORITHM")
    access_token_expire_minutes: int = Field(60 * 24, env="ACCESS_TOKEN_EXPIRE_MINUTES")
    qdrant_host: str = Field("localhost", env="QDRANT_HOST")
    qdrant_port: int = Field(6333, env="QDRANT_PORT")
    qdrant_collection: str = Field("financial_documents", env="QDRANT_COLLECTION")
    embeddings_model_name: str = Field("all-MiniLM-L6-v2", env="EMBEDDINGS_MODEL_NAME")
    chunk_size: int = Field(1024, env="CHUNK_SIZE")
    chunk_overlap: int = Field(256, env="CHUNK_OVERLAP")
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
