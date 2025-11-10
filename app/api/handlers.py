from fastapi import APIRouter, UploadFile, File
from typing import Annotated
from app.utils.pdf_processor import save_pdf_upload, extract_pdf_text

router = APIRouter(prefix="/analyse", tags=["analyse"])


@router.post("/analyse/")
async def analyse(file: UploadFile):
    """
    Primary API endpoint for file analysis.

    Accepts a PDF file, extracts text, and returns analysis results.

    """
    # to be modularised for different file types

    saved_path = await save_pdf_upload(file)
    result = extract_pdf_text(saved_path, file)
    # result = openai_call()
    return result 


@router.post("/analyse-multiple/")
async def upload_files(files: Annotated[list[UploadFile], File(description="Series of files to be analysed by the LLM integration")] | None = None): 
    if len(files) == 0: 
        return {"message": "failed to upload files"}
    return {"filenames": [file.filename for file in files]}