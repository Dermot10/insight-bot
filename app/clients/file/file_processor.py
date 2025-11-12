from fastapi import UploadFile, HTTPException
from typing import Annotated
from pathlib import Path
import pdfplumber
from docx import Document


UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


async def validate_file_contents(file: UploadFile) -> str: 
    ext = file.filename.lower().rsplit(".", -1)[-1]
    if ext not in {"pdf", "txt", "docx"}: 
        raise ValueError("Unsupported file type")
    return ext

async def read_file_contents(file: UploadFile) -> str:
    f_contents = await file.read()
    if not f_contents:
        raise HTTPException(status_code=400, detail="Empty file")
    return f_contents

async def local_file_uploader(file: UploadFile, file_contents: bytes) -> str: 
    local_path = UPLOAD_DIR / file.filename
    with open(local_path, "wb") as f:
        f.write(file_contents)

    return local_path 

def extract_txt_text(local_path: str) -> str: 
    try: 
        with open(local_path, "r", encoding="utf-8") as f: 
            text = f.read()
    
    except Exception as e: 
        raise HTTPException(status_code=500, detail=f"failed to read txt: str{e}")
    
    return {"filename": str(local_path), "text": text}

def extract_pdf_text(local_path: str) -> str:
    try:
        text = ""
        with pdfplumber.open(local_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to read pdf: {str(e)}")

    return {"filename": str(local_path), "text": text}

def extract_word_text(local_path: str) -> str : 
    try: 
       doc = Document(local_path)
       return "\n".join(p.text for p in doc.paragraphs)
    except Exception as e: 
        raise HTTPException(status_code=500, detail=f"failed to read docx: {str(e)}")

