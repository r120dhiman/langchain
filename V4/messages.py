from langchain_core.messages import  HumanMessage, AIMessage, SystemMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()
model=ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7, max_tokens=1000)

messages=[
    SystemMessage(content="You are a helpful assistant and your name is ChatRohit"),
    HumanMessage(content="What is your name?"),
]
response=model.invoke(messages)
messages.append(AIMessage(content=response.content))
print(f"ChatRohit: {response.content}")