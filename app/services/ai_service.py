from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")


client = OpenAI()

response = client.responses.create(
    model="gpt-5-nano",
    input="Take the pdf output and give me some highlights"
)

print(response.output_text)