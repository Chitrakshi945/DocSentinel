import fitz
from pathlib import Path
from fastapi import HTTPException

def extract_text_from_pdf(file_path: Path):
    try:
        doc = fitz.open(file_path)

        if len(doc) == 0:
            raise HTTPException(
                status_code=400,
                detail="Empty PDF."
            )

        text = ""

        for page in doc:
            text += page.get_text()

        return {
            "pages": len(doc),
            "text": text
        }

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid or corrupted PDF."
        )