from typing import Annotated
from fastapi import HTTPException

from app.metrics import FILE_PROCESSING_TIME
from .service_helper import FileOperations
from app.logger import logger
from app.metrics import FILE_PROCESSING_FAILURES, FILE_EXTRACTION_ERRORS, OPENAI_ERRORS, FILE_PROCESSING_TIME, OPENAI_REQUEST_TIME
from app.exceptions.exceptions import FileProcessingError, FileExtractionError, OpenAiProcessingError
from app.clients.file.file_processor import validate_file_contents, read_file_contents, local_file_uploader
from app.clients.openai.ai_client import summarise_with_openai


async def analyse_file(file):
    """Service code to analyse file"""
    f_ops = FileOperations(validate_file_contents, read_file_contents,local_file_uploader)

    try:
        with FILE_PROCESSING_TIME.time():
            extension = await f_ops.validate(file)
            f_contents =  await f_ops.read(file)
            f_path = await f_ops.upload(file, f_contents) 
            logger.info(f"{file.filename} - succesfully processed")
    except FileProcessingError as e: 
        FILE_PROCESSING_FAILURES.inc()
        logger.warning(f"Validation and further processing failed for {file.filename}: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

    try: 
        if extension == "txt": 
            text = f_ops.txt_extractor(f_path)
            logger.info(f"txt file - {file.filename} - succesfully extracted")
        elif extension == "pdf": 
            text = f_ops.pdf_extractor(f_path)
            logger.info(f"pdf file - {file.filename} - succesfully extracted")
        elif extension == "docx": 
            text = f_ops.docx_extractor(f_path)
            logger.info(f"docx file - {file.filename} - succesfully extracted")
        else:
            raise ValueError("Unsupported file type")

    except FileExtractionError as e: 
        FILE_EXTRACTION_ERRORS.inc()
        logger.warning(f"Text extraction failed for {file.filename}: {e}")
        raise
    
    try:
        with OPENAI_REQUEST_TIME.time(): 
            response = summarise_with_openai(text)
            return response
    except OpenAiProcessingError as e:
        OPENAI_ERRORS.inc()
        logger.error(f"OpenAI API call failed: {e}")
        raise

        

async def Execute(file) -> str: 
    try: 
        output = await analyse_file(file)
        return output
    except Exception as e: 
        logger.warning(f"failed to execute file analysis process - {e}")
        raise 