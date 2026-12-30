import requests
from dotenv import load_dotenv
import os


load_dotenv()
api_key=os.getenv('OPENAI_API_KEY')

response=requests.post(
    'https://api.openai.com/v1/responses',
    headers={
        "Authorization":f"Bearer {api_key}",
        "Content-Type":"application/json"
    },
    json={
        "model":"gpt-6-luna",
        "input":"Which programming language is suitable for AI?"
    }
)

data=response.json()
print(data)

