from langchain_classic.output_parsers.structured import (
    StructuredOutputParser,
    ResponseSchema
)

from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv("01_model/.env")

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

response_schemas = [
    ResponseSchema(
        name="name",
        description="Name of the person"
    ),
    ResponseSchema(
        name="age",
        description="Age of the person"
    ),
    ResponseSchema(
        name="profession",
        description="Profession of the person"
    )
]

parser = StructuredOutputParser.from_response_schemas(response_schemas)

template = PromptTemplate(
    template="Tell me about {person}\n{format_instructions}",
    input_variables=["person"],
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    }
)

chain = template | model | parser

result = chain.invoke({"person": "Albert Einstein"})

print(result)
print(type(result))