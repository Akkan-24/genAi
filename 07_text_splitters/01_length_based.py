from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('06_document_loader\dl-curriculum.pdf')
docs= loader.load()
Splitter=CharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=0,
    separator=''
)

result = Splitter.split_documents(docs)
print(len(result))
print(result[0].page_content)