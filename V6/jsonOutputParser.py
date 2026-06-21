from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
import os

load_dotenv();

llm= HuggingFaceEndpoint(
    repo_id="meta-llama/Meta-Llama-3-8B-Instruct",
    task="text-generation",
    huggingfacehub_api_token=os.getenv("HUGGINGFACE_API_KEY"),
    temperature=1.4,
)

model= ChatHuggingFace(llm=llm)


parser= JsonOutputParser()

prompt = PromptTemplate(
    input_variables=[],
    template="""
Generate ONLY a valid JSON object with keys:
name, age, city.

Do NOT include:
- explanation
- code
- markdown
- text outside JSON

{format_instructions}
""",
    partial_variables={"format_instructions": parser.get_format_instructions()}
)

# finalp= prompt.format()
# response= model.invoke(finalp)

chain= prompt | model | parser
response= chain.invoke({})
print(response)