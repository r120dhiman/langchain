# no longer works with the new version of langchain, structured output parser is used instead of json output parser. Please refer to structuredOutput.py for the updated code.
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
import os


load_dotenv();

llm= HuggingFaceEndpoint(
    repo_id="meta-llama/Meta-Llama-3-8B-Instruct",
    task="text-generation",
    huggingfacehub_api_token=os.getenv("HUGGINGFACE_API_KEY"),
    temperature=0.1,
)

model= ChatHuggingFace(llm=llm)
schema=[
    ResponseSchema(name="name", description="The name of the person"),
    ResponseSchema(name="age", description="The age of the person"),
    ResponseSchema(name="city", description="The city where the person lives")
]

parser= StructuredOutputParser.from_response_schemas(schema)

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


result= prompt | model |parser
response= result.invoke({})
print(response)