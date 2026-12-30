import streamlit as st
from google.genai import Client
from dotenv import load_dotenv


load_dotenv()

st.title('Gen AI: Chat App')
question=st.text_input('Type your questions')

if st.button('SEND'):
    if question.strip():
        st.text('You : '+ question)
        with st.spinner('Loading answer....'):
            client=Client()
            response=client.interactions.create(
                model='gemini-3.5-flash-lite',
                input=question
            )
            st.text("AI : "+ response.output_text)
    else:
        st.text('Enter your question')