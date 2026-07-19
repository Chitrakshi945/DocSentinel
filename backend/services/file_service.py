from pathlib import Path
import shutil
from fastapi import UploadFile, HTTPException

#client uploads file via FastAPI
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

async def save_file(file: UploadFile):
    file_path = UPLOAD_DIR / file.filename

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return file_path

#types that are allowed to be uploaded
ALLOWED_TYPES = {
    "application/pdf",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    "application/vnd.openxmlformats-officedocument.presentationml.presentation",
    "text/plain",
    "image/png",
    "image/jpeg",
}

#Checks uploaded file type 
async def save_uploaded_file(file: UploadFile):
    # Validate MIME type
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type."
        )
    
    file_path = UPLOAD_DIR / file.filename

# Save file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Return metadata
    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "path": str(file_path)
    }