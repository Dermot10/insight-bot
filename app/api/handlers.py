from fastapi import APIRouter, UploadFile, File
from typing import Annotated

from app.service.file_analyser_service import analyse_file


router = APIRouter(prefix="/analyse", tags=["analyse"])


@router.post("/analyse/")
async def analyse(file: UploadFile):
    """
    Primary API endpoint for file analysis.

    Accepts a file, processes the contents, and returns an analysis/summary.

    """
    output = analyse_file(file)
    # returns analysis from openai
    return 



@router.post("/analyse-multiple/")
async def upload_files(files: Annotated[list[UploadFile], File(description="Series of files to be analysed by the LLM integration")] | None = None): 
    # if len(files) == 0: 
    #     return {"message": "failed to upload files"}
    # return {"filenames": [file.filename for file in files]}
    pass