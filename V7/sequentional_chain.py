from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt1 = PromptTemplate(
    template='generate a detailed report about {topic}',
    input_variables=['topic']
)

prompt2= PromptTemplate(
    template='write a summary of the following {detailed_report}',
    input_variables=['detailed_report']
)

model= ChatOpenAI(model='gpt-3.5-turbo', temperature=0.9)

parser= StrOutputParser()

chain =prompt1|model| parser| prompt2|model| parser

result= chain.invoke({'topic':"India"})
print(result)
chain.get_graph().print_ascii()