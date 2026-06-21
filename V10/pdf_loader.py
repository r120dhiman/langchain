from langchain_community.document_loaders import PyPDFLoader
loader=PyPDFLoader("test.pdf")
pages=loader.load()
print(pages[0].page_content)
print(pages[0].metadata)