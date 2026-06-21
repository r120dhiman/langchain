# In this particular file we are building a chatbot which takes the topic as input from the user then do research on it and procides a summary.
# Then that summary is used to generate a short summary of 2-3 lines which is finally returned to the user.
# Without usinf the strOutputParsar
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
import os

load_dotenv();

llm= HuggingFaceEndpoint(
    repo_id="MiniMaxAI/MiniMax-M2.7",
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
    template="You are a helpful assistant who is an expert in summarization. You will be given a detailed report and you have to summarize it in 2-3 lines. The detailed report is {detailed_report}"
)

# Taking input from the user
topic= input("Enter the topic you want to research on: ")

#Generating the detailed report first
detailed_report= model.invoke(detailed_prompt.format(topic=topic))

#Generating the summary from the detailed report
summary= model.invoke(summary_prompt.format(detailed_report=detailed_report.content))

# Returning the summary to the user
print("Summary: ", summary.content)