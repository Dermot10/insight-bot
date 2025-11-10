# pdf processing helper function 
# extract text from pdf for LLM digestion
from fastapi import FastAPI, UploadFile, File, HTTPException
import pdfplumber
from typing import Annotated
from pathlib import Path


UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


async def save_pdf_upload(file): 
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="File must be a PDF")

    contents = await file.read()
    if not contents:
        raise HTTPException(status_code=400, detail="Empty file")

    local_path = UPLOAD_DIR / file.filename
    with open(local_path, "wb") as f:
        f.write(contents)

    return local_path 

def extract_pdf_text(local_path, file ):
    try:
        text = ""
        with pdfplumber.open(file.file) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to read PDF: {str(e)}")

    return {"filename": str(local_path), "text": text}