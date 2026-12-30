#human and system message
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage,HumanMessage
from dotenv import load_dotenv

load_dotenv()
model=ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

sys_message=SystemMessage(content='Act like a python trainer and answer in 2 lines')
question=HumanMessage(content='What is python?')
response=model.invoke(
    [sys_message,question]
)


print(response.content)