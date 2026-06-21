from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableBranch, RunnableLambda
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from typing import Literal

class Feedback(BaseModel):
    sentiment: Literal["Positive", "Negative"] = Field(..., description="The sentiment of the feedback")

load_dotenv()
model= ChatOpenAI(model='gpt-3.5-turbo', temperature=0.9)
parser= StrOutputParser()
parser2=PydanticOutputParser(pydantic_object=Feedback)

prompt1 = PromptTemplate(
    template="Classify the following feedback as positive or negative: {feedback}",
    # " and the format instructions are : {format_instructions}",
    input_variables=["feedback"],
    # partial_variables={"format_instructions": parser2.get_format_instructions()}
)
prompt2= PromptTemplate(
    template='write an appropriate  response to the following negative feedback: {feedback}',
    input_variables=['feedback']
)
prompt3= PromptTemplate(
    template='write an appropriate  response to the following positive feedback: {feedback}',
    input_variables=['feedback']
)
# classification_chain = prompt1 | model | parser2
classification_chain = prompt1 | model.with_structured_output(Feedback)
review= input("Enter your feedback: ");
feedbackSentiment=classification_chain.invoke({"feedback": review})
print(feedbackSentiment)

branch_chain=RunnableBranch(
    (lambda x: x.sentiment == "Positive", prompt3|model|parser),
    (lambda x: x.sentiment == "Negative", prompt2|model|parser),
    RunnableLambda(lambda x: "Could not classify the feedback sentiment.")
)

final_chain=classification_chain|branch_chain
result= final_chain.invoke({"feedback": review})
print(result)
final_chain.get_graph().print_ascii()