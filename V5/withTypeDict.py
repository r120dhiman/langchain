from langchain_openai import ChatOpenAI
from typing import TypedDict, Annotated, Optional
from dotenv import load_dotenv

load_dotenv()
un_model=ChatOpenAI(model="gpt-4o-mini", temperature=0.9)
class Review(TypedDict):
    #without annotation, it will be treated as a string by default
    # summary: str
    # sentiment: str
    key_themes:Annotated[list[str], "The main themes or topics discussed in the review in the form of a list"]
    summary: Annotated[str, "A brief summary of the review"]
    sentiment: Annotated[str, "The overall sentiment of the review, e.g., positive, negative, neutral"]
    pros: Annotated[Optional[list[str]], "A list of positive aspects mentioned in the review"]
    cons: Annotated[Optional[list[str]], "A list of negative aspects mentioned in the review"]
    length:Annotated[int, "The length of the review in terms of word count"]
model= un_model.with_structured_output(Review)
input_txt=input("Please enter your review: ")
response=model.invoke(input_txt)
print(response)