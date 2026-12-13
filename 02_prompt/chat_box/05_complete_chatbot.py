
import streamlit as st
from dotenv import load_dotenv
from pathlib import Path

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI

# Load API key
load_dotenv("01_model/.env")

# Initialize model
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

# Chat history file
HISTORY_FILE = Path("02_prompt/chat_box/chat_history.txt")

# Create directory if it doesn't exist
HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)

# Initialize session state
if "chat_history" not in st.session_state:

    st.session_state.chat_history = []

    # Load previous conversation
    if HISTORY_FILE.exists():

        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()

        for line in lines:
            line = line.strip()

            if line.startswith("Human:"):
                st.session_state.chat_history.append(
                    HumanMessage(content=line[6:].strip())
                )

            elif line.startswith("AI:"):
                st.session_state.chat_history.append(
                    AIMessage(content=line[3:].strip())
                )


# Chat template
chat_template = ChatPromptTemplate([
    ("system", "You are a helpful customer support agent."),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{query}")
])

# User input
user_input = st.text_input("Enter your question:")

if st.button("Submit"):

    if user_input:

        # Create prompt
        prompt = chat_template.invoke({
            "chat_history": st.session_state.chat_history,
            "query": user_input
        })

        # Get response
        result = model.invoke(prompt)

        answer = result.content

        # Save messages in session state
        st.session_state.chat_history.append(
            HumanMessage(content=user_input)
        )

        st.session_state.chat_history.append(
            AIMessage(content=answer)
        )

        # Save messages permanently in text file
        with open(HISTORY_FILE, "a", encoding="utf-8") as f:
            f.write(f"Human: {user_input}\n")
            f.write(f"AI: {answer}\n")

        st.write("**AI:**", answer)

    else:
        st.warning("Please enter a question.")
