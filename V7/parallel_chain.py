from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

load_dotenv()

prompt1 = PromptTemplate(
    template='generate notes for a 12 grade student on the {topic}',
    input_variables=['topic']
)

prompt2= PromptTemplate(
    template='design a quiz of mcq on the topic for a 12 grade student {topic}',
    input_variables=['topic']
)

prompt3 =PromptTemplate(
    template='merge the following notes and quiz in a single document as provided: noted: {notes}, questions: {mcq}',
    input_variables=['notes', 'mcq']
)

model= ChatOpenAI(model='gpt-3.5-turbo', temperature=0.9)

parser= StrOutputParser()

parallel_chain= RunnableParallel({
    "notes": prompt1|model| parser,
    "mcq": prompt2|model| parser
})

merge_chain =prompt3|model| parser

chain=parallel_chain| merge_chain

result= chain.invoke({'topic':"oxidations reactions"})
print(result)
chain.get_graph().print_ascii()