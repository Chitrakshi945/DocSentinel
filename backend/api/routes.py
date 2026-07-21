from app.config import VERSION
from models.schemas import Message, EchoResponse
from fastapi import APIRouter, UploadFile, File
from services.file_service import save_uploaded_file
from services.parser_service import extract_text_from_pdf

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
@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    return await save_uploaded_file(file)

@router.post("/extract")
async def extract_text(file: UploadFile = File(...)):
    file_path = await save_uploaded_file(file)
    result = extract_text_from_pdf(file_path)

    return {
        "filename": file.filename,
        "pages": result["pages"],
        "text": result["text"]
    }