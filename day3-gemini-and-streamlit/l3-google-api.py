import requests
from dotenv import load_dotenv
import os


load_dotenv()
api_key=os.getenv('GEMINI_API_KEY')

response=requests.post(
    'https://generativelanguage.googleapis.com/v1beta/interactions',
    headers={
        "x-goog-api-key":f"{api_key}",
        "Content-Type":"application/json"
    },
    json={
        "model":"gemini-3.5-flash-lite",
        "input":"Who is chief minister of Maharashtra?"
    }
)

data=response.json()
print(data)

