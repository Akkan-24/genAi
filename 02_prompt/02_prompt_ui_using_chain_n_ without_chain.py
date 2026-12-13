from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate,load_prompt

load_dotenv("01_model/.env")

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
st.header('Reasearch Tool')

paper_input = st.selectbox( "Select Research Paper Name", ["Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"] )

style_input = st.selectbox( "Select Explanation Style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"] ) 

length_input = st.selectbox( "Select Explanation Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"] )


# without using the chain
# user_input= f"""
#     Summarize the research paper: {paper_input}

#     Explanation Style: {style_input}

#     Explanation Length: {length_input}

# """

# if st.button("Submit"):
#     if user_input:
#         result = model.invoke(user_input)
#         st.write(result.content[0]["text"])
#     else:
#         st.write("Please enter a question.")


# using chain

template = PromptTemplate(
    input_variables=['paper_input', 'style_input', 'length_input'],
    template="""
    Summarize the research paper: {paper_input}.
    Explanation Style: {style_input}.
    Explanation Length: {length_input}.
    """
)

if st.button('Submit'):
    chain = template | model
    result = chain.invoke({
        'paper_input':paper_input,
        'style_input':style_input,
        'length_input':length_input
    })
    st.write(result.content[0]["text"])

