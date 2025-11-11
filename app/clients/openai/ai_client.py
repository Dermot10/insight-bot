import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")


client = OpenAI()

async def analyse_text(text: str): 
    """
    OpenAI API call
    
    Accepts extracted file data and sends it to LLM for generative response. 

    """
    response = client.responses.create(
        model="gpt-5-nano",
        instructions="You are a concise assistant that summarises given documents clearly and yet you have a whimsical and charming side to you",
        input= f"Take the document's output and give me some highlights, in no more than 10 bullet points {text}"
    )

    return response.output_text