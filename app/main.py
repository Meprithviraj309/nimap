from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routes import auth, documents, roles, rag, users

app = FastAPI(
    title="Financial Document Management System",
    version="0.1.0",
    description="FastAPI backend for financial document CRUD, RBAC, JWT auth, and semantic RAG search."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(documents.router, prefix="/documents", tags=["documents"])
app.include_router(roles.router, prefix="/roles", tags=["roles"])
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(rag.router, prefix="/rag", tags=["rag"])

@app.get("/")
def root():
    return {"message": "Financial Document Management System API"}
