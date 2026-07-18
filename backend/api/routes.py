from fastapi import APIRouter
from app.config import VERSION
from models.schemas import Message, EchoResponse

router=APIRouter()

@router.get("/")
def root():
    return {"message": "Welcome to DocSentinel"}

@router.get("/health")
def health():
    return {
        "status": "healthy"
    }

@router.get("/version")
def version():
    return {
        "version": VERSION
    }

@router.post("/echo", response_model=EchoResponse)
def echo(message: Message):
    return {
        "received": message.text
    }

@router.get("/documents/{document_id}")
def get_document(document_id: int):
    return {
        "document_id": document_id,
        "message": f"Fetching document {document_id}"
    }

@router.get("/search")
def search_documents(query: str, limit: int = 5):
    return {
        "query": query,
        "limit": limit
    }