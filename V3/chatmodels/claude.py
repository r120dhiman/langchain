from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()
model= ChatAnthropic(model="claude-2", temperature=0.9)
response = model("What is the capital of France?")
print(response)