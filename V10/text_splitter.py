from langchain_text_splitters import CharacterTextSplitter

# ✅ Read the file content first
with open("example.txt", "r", encoding="utf-8") as f:
    docs = f.read()

text_splitter = CharacterTextSplitter(chunk_size=100, chunk_overlap=0)
texts = text_splitter.create_documents([docs])
print(texts[0].page_content)