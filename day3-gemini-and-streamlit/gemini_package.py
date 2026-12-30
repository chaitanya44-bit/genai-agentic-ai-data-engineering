from google.genai import Client
from dotenv import load_dotenv

load_dotenv()
client=Client()

response= client.interactions.create(
    model="gemini-3.5-flash-lite",
    input="who is deputy chief minister of Maharashtra"
)

print(response.output_text)