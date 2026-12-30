from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model=ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

sys_message="""
    act like a travel assistant
    -answer only travel related questions
    -if someone is asking anything other than travel related question, politely refuse to answer by saying 
    sorry, I am a travel assistant agent, I dont have that information.
"""
question=input("Enter your query:")
response=model.invoke([
    ('system',sys_message),
    ('human',question)
])

print(response.content)