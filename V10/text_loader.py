from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

model= ChatOpenAI(model='gpt-3.5-turbo', temperature=0.9)
parser= StrOutputParser()
prompt= PromptTemplate(
    template="Summrize the text in 5 points''' {topic} '''",
    input_variables=["topic"])
loader = TextLoader("example.txt", encoding="utf-8")
docs = loader.load()
chain =prompt | model |parser
res=chain.invoke({"topic":docs[0].page_content})
print(res)

