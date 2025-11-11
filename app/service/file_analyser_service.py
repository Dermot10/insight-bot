# service code - metrics / logging / orhestration 
# call client components in order, error handling
from http.client import HTTPException
from app.main import logger
from .file_analyser_service import FileOperations
from app.exceptions.exceptions import FileProcessingError, FileExtractionError, OpenAiProcessingError
from app.clients.file.file_processor import validate_file_contents, local_file_uploader


async def analyse_file(file):
    f_ops = FileOperations(validate_file_contents, local_file_uploader)

    try: 
        extension = await f_ops.validate(file)
        f_contents =  await f_ops.read(file)
        f_path = await f_ops.upload(file, f_contents)

        try: 
            if extension == "txt": 
                text = f_ops.txt_extractor(f_path)
                #success metric
            elif extension == "pdf": 
                text = f_ops.pdf_extractor(f_path)
            elif extension == "docx": 
                text = f_ops.docx_extractor(f_path)
            else:
                raise ValueError("Unsupported file type")
        except FileExtractionError as e: 
            logger.warning(f"Text extraction failed for {file.filename}: {e}")
            #failure metric
        
        try:
            # openai process next
            pass
        except OpenAiProcessingError as e:
             
            pass 

    except FileProcessingError as e: 
        logger.warning(f"Validation and further processing failed for {file.filename}: {e}")
        # failure metric
        raise HTTPException(status_code=500, detail="Internal server error")
    finally: 
        pass

def Execute(): 
    #run process
    pass