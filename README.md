# Financial Document Management System

A FastAPI backend for financial document CRUD, JWT authentication, RBAC, and semantic search using RAG.

## Features

- JWT authentication with user registration and login
- Role-based access control for admin, uploader, and viewer roles
- PDF upload, text extraction, chunking, and document storage
- Qdrant vector store for document chunk embeddings
- Semantic search endpoint for financial insights
- Swagger UI available at `/docs`

## Project Structure

- `app/main.py` - FastAPI application entrypoint
- `app/database.py` - SQLAlchemy engine and session setup
- `app/models/` - relational database entities
- `app/schemas/` - request and response models
- `app/routes/` - API routers
- `app/services/` - business logic for auth, documents, roles, and RAG
- `app/embeddings/` - sentence-transformer embedding wrapper
- `app/rag/` - Qdrant vector store integration
- `app/utils/` - security, dependencies, and document utilities

## Getting Started

1. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

2. Run the API:

```bash
uvicorn app.main:app --reload
```

3. Open docs:

- http://127.0.0.1:8000/docs

## Environment Variables

Create a `.env` file to override defaults:

```env
DATABASE_URL=sqlite:///./data/app.db
JWT_SECRET=supersecretjwtkey
QDRANT_HOST=localhost
QDRANT_PORT=6333
QDRANT_COLLECTION=financial_documents
EMBEDDINGS_MODEL_NAME=all-MiniLM-L6-v2
```

## Docker

Use `docker-compose.yml` to run Postgres and Qdrant locally.

## API Endpoints

- `POST /auth/register`
- `POST /auth/login`
- `POST /documents/upload`
- `GET /documents`
- `GET /documents/search`
- `GET /documents/{document_id}`
- `DELETE /documents/{document_id}`
- `POST /roles/create`
- `POST /users/assign-role`
- `GET /users/{id}/roles`
- `GET /users/{id}/permissions`
- `POST /rag/index-document`
- `DELETE /rag/remove-document/{id}`
- `POST /rag/search`
- `GET /rag/context/{document_id}`
