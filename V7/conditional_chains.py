from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from pydantic import BaseModel, Field
from typing import Literal

load_dotenv()
#Prompt defined
prompt1 = PromptTemplate(
    template='classify the sentiment of the following review in positive or negative  as 1 for positive and 0 for negative and dont mention anything else like negative or poristive in bracket or something else just return the integer of the review {review}',
    input_variables=['review']
)

prompt2 = PromptTemplate(
    template="""
You are a customer support assistant.

Conversation summary:
{summary}

User query:
{query}

Reply naturally and accurately.
Do not invent facts or details.
""",
    input_variables=["query", "summary"]
)

prompt3= PromptTemplate(
    template=' draft a query out of this review {review}',
    input_variables=['review']
)
prompt4 = PromptTemplate(
    template="""
Update the conversation summary.

Previous summary:
{summary}

Latest user query:
{query}

Assistant response:
{response}

Keep the summary factual and concise.
Do not add information not present in the conversation.
""",
    input_variables=["summary", "query", "response"]
)

#Model defined
model= ChatOpenAI(model='gpt-3.5-turbo', temperature=0.9)
#Parser defined
parser= StrOutputParser()
#Chains defined
##Classifier_chain
classifier_chain=prompt1|model|parser
gen_query_chain=prompt3|model|parser
conv_summary_chain=prompt4|model|parser
conv_chain=prompt2|model|parser
rev=input("Enter your review here ")
classifier_res=classifier_chain.invoke(rev)
#Main logice defined
print(classifier_res)
summary=""
print("\n")
if classifier_res == 0 or classifier_res== '0':
    gen_query=gen_query_chain.invoke(rev)
    suma=conv_summary_chain.invoke({'summary':summary,'query':gen_query,'response':""})
    summary=suma
    while True:
        response=conv_chain.invoke({'query':gen_query, 'summary':suma})
        print(response)
        print("\n\n\n")
        suma=conv_summary_chain.invoke({
    "summary": summary,
    "query": gen_query,
    "response": response
})
        summary=suma
        inp=input("Any other query or else enter exit\n")
        if inp== 'exit' or inp=='EXIT':
            print("Thank you for the conversation. Goodbye!")
            break
        gen_query=inp
else:
    print("Thanks for sharing ur review")
# chain.get_graph().print_ascii()