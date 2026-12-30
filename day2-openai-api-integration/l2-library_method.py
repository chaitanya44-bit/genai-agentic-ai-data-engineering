from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
#creatin object for openai
client=OpenAI()

response=client.responses.create(
    model="gpt-6-luna",
    input="Who is the prime minister of India?"
)
print(response.output_text)