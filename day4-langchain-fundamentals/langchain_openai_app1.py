from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

model=ChatOpenAI(model='gpt-6-luna')

response=model.invoke('Who is Ambadas Danve in Maharashtra?')
print(response.content)