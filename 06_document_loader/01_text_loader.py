from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import TextLoader
from dotenv import load_dotenv

load_dotenv("01_model/.env")

model= ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

prompt = PromptTemplate(
    template='Write a summary for the following poem - \n {poem}',
    input_variables=['poem']
)

parser=StrOutputParser()

loader = TextLoader("06_document_loader/cricket.txt",encoding="utf-8")


docs=loader.load()
print(docs)  #contain both metadata and page_content
print("-----------------------------------------------------------------")
print(type(docs))
print("-----------------------------------------------------------------")
print(len(docs))
print("-----------------------------------------------------------------")
print(docs[0].page_content)
print("-----------------------------------------------------------------")
print(docs[0].metadata)
print("-----------------------------------------------------------------")

chain = prompt | model | parser

print(chain.invoke({'poem':docs[0].page_content}))




print(chain.invoke({'question':'What is the prodcut that we are talking about?', 'text':docs[0].page_content}))