from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel


load_dotenv()
model= ChatOpenAI(model='gpt-3.5-turbo', temperature=0.9)
parser= StrOutputParser()

prompt1= PromptTemplate(
    template="Generate a tweet about {topic}",
    input_variables=["topic"]
)
prompt2= PromptTemplate(
    template="Generate a linkedin post about {topic}",
    input_variables=["topic"]
)

parallel_chain=RunnableParallel({
    "tweet":RunnableSequence(prompt1, model, parser),
    "linkedin_post": RunnableSequence(prompt2, model, parser)
})

print(parallel_chain.invoke({"topic": "programming"}))
