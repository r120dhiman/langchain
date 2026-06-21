from transformers import pipeline
from langchain_huggingface import HuggingFacePipeline

pipe = pipeline(
    "text-generation",
    model="gpt2",
    max_new_tokens=100
)

llm = HuggingFacePipeline(pipeline=pipe)

result = llm.invoke("What is the capital of France?")
print(result)