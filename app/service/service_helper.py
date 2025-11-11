from app.clients.file.file_processor import (
    extract_pdf_text, 
    extract_txt_text, 
    extract_word_text
)

class FileOperations:
    def __init__(self, validator, reader, uploader):  
        self.validator = validator
        self.reader = reader 
        self.uploader = uploader
    
    async def validate(self, file) -> str:
        return await self.validator(file)
     
    async def read(self, file) -> str: 
        return await self.reader(file)

    async def upload(self, file, file_contents: bytes) -> str: 
        return await self.uploader(file, file_contents)

    @staticmethod
    def pdf_extractor(file_path: str) -> str:
        # stateless helper 
        return extract_pdf_text(file_path)

    @staticmethod
    def txt_extractor(file_path: str) -> str: 
        return extract_txt_text(file_path)
    
    @staticmethod
    def docx_extractor(file_path: str) -> str: 
        return extract_word_text(file_path)
