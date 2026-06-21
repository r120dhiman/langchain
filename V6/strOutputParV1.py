# In this particular file we are building a chatbot which takes the topic as input from the user then do research on it and procides a summary.
# Then that summary is used to generate a short summary of 2-3 lines which is finally returned to the user.
# With strOutputParsar
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os

load_dotenv();

llm= HuggingFaceEndpoint(
    repo_id="meta-llama/Meta-Llama-3-8B-Instruct",
    task="text-generation",
    huggingfacehub_api_token=os.getenv("HUGGINGFACE_API_KEY")
)

model= ChatHuggingFace(llm=llm)

#Defining the prompt template
detailed_prompt= PromptTemplate(
    input_variables=["topic"],
    template="You are a helpful assistant who is an expert in research. You will be given a topic and you have to do research on it and provide a detailed report of the topic. The topic is {topic}"
)

summary_prompt= PromptTemplate(
    input_variables=["detailed_report"],
    template="""

Summarize the following text in STRICTLY 2-3 lines.

Do not explain, do not add reasoning, do not repeat the prompt.

TEXT:

{detailed_report}

"""
)
# Creating the output parser
parser= StrOutputParser()

#forming the chain
chain= detailed_prompt | model | parser | summary_prompt | model | parser

#Take user input
topic= input("Enter the topic you want to research on: ")

#Run the chain and print the output
output= chain.invoke({"topic":topic})
print("Summary: ", output)