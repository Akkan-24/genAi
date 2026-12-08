from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st
#from langchain_core.prompts import PromptTemplate,load_prompt

load_dotenv("01_model/.env")

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

user_input = st.text_input("Enter your question:")

if st.button("Submit"):
    if user_input:
        result = model.invoke(user_input)
        st.write(result.content[0]["text"])
    else:
        st.write("Please enter a question.")
