from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import Optional
from pydantic import BaseModel, EmailStr, Field

load_dotenv()
un_model=ChatOpenAI(model="gpt-4o-mini", temperature=0.9)
class Review(BaseModel):
    key_themes: list[str] = Field(..., description="The main themes or topics discussed in the review in the form of a list")
    summary: str = Field(..., description="A brief summary of the review")
    sentiment: str = Field(..., description="The overall sentiment of the review, e.g., positive, negative, neutral")
    pros: Optional[list[str]] = Field(None, description="A list of positive aspects mentioned in the review")
    cons: Optional[list[str]] = Field(None, description="A list of negative aspects mentioned in the review")
    length: int = Field(..., description="The length of the review in terms of word count")

model= un_model.with_structured_output(Review)
input_txt=input("Please enter your review: ")
response=model.invoke(input_txt)
print(response)