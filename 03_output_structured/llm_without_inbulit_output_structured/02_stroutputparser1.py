from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv("01_model/.env")

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

parser = StrOutputParser()

# 1st prompt -> detailed report
template1 = PromptTemplate(
    template='Write a detailed report on {topic}',
    input_variables=['topic']
)

# 2nd prompt -> summary
template2 = PromptTemplate(
    template='Write a 5 line summary on the following text. /n {text}',
    input_variables=['text']
)

# without chain 
result=parser.invoke(model.invoke(template1.invoke({'topic':'black hole'})))
result1=parser.invoke(model.invoke(template2.invoke({'text':result})))
print(result1)

#using chain 
chain= template1 | model | parser | template2|model|parser
result2 = chain.invoke('AI')
print(result2)

