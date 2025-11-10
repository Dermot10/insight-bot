from fastapi import APIRouter, UploadFile, File
from typing import Annotated


router = APIRouter(prefix="/analyse", tags=["analyse"])


@router.post("/analyse/")
async def analyse(file: UploadFile):
    """
    Primary API endpoint for file analysis.

    Accepts a file, processes the contents, and returns an analysis/summary.

    """
    # agnostic for prominent file types
    # parse, validate, process, response
    # validated, processed at service level, 
    
    return 


@router.post("/analyse-multiple/")
async def upload_files(files: Annotated[list[UploadFile], File(description="Series of files to be analysed by the LLM integration")] | None = None): 
    # if len(files) == 0: 
    #     return {"message": "failed to upload files"}
    # return {"filenames": [file.filename for file in files]}
    pass