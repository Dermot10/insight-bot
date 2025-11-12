import os
import asyncio
from openai import OpenAI
from dotenv import load_dotenv

from app.exceptions.exceptions import OpenAiProcessingError

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")


client = OpenAI()

def summarise_with_openai(text: str): 
    """
    OpenAI API call
    
    Accepts extracted file data and sends it to LLM for generative response. 

    """
    try:
        # must be synchronous, to allow LLM to complete text generation
        response = client.responses.create(
            model=os.getenv("MODEL"),
            instructions= os.getenv("INSTRUCTIONS"),
            input= f"""
            Take the document's output and give me some highlights,
            somewhere between about 10-15 bullet points is adequate:
            
            {text}
            
            """
        )
    except Exception as e: 
        raise OpenAiProcessingError(f"OpenAI API call failed: {str(e)}")
  

    return response.output_text