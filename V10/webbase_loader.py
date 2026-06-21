from langchain_community.document_loaders import WebBaseLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

model= ChatOpenAI(model='gpt-3.5-turbo', temperature=0.9)
parser= StrOutputParser()
prompt= PromptTemplate(
    template="Answer the following question''' {question} ''' and the document is ''' {document} '''",
    input_variables=["question", "document"])
link= "https://substack.com/home/post/p-197030553"
loader=WebBaseLoader(link)
docs=loader.load()
question=input("Enter your question: ")
chain=prompt|model|parser
res=chain.invoke({"question":question, "document":docs[0].page_content})
print(res)