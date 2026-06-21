from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence


load_dotenv()
model= ChatOpenAI(model='gpt-3.5-turbo', temperature=0.9)
parser= StrOutputParser()

prompt= PromptTemplate(
    template="Write a joke about {topic}",
    input_variables=["topic"]
)

chain= RunnableSequence(prompt, model, parser)
print(chain.invoke({"topic": "programming"}))
