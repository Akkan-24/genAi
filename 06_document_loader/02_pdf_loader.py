from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('06_document_loader\dl-curriculum.pdf')

docs = loader.load()
print(docs)
print('-----------------------------')

print(len(docs))

print(docs[0].page_content)
print(docs[1].metadata)
print(docs[1].page_content)