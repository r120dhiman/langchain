from langchain_openai import ChatOpenAI
from langchain_core.messages import  HumanMessage, AIMessage, SystemMessage
from dotenv import load_dotenv

load_dotenv()
model=ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7, max_tokens=1000)
chat_history=[
    SystemMessage(content="You are a helpful assistant and your name is ChatRohit"),
]

while True:
    user_input=input("You: ")

    chat_history.append(HumanMessage(content=user_input))

    if user_input.lower() in ["exit", "quit"]:
        print("Exiting chatbot. Goodbye!")
        break
    response=model.invoke(chat_history)
    chat_history.append(AIMessage(content=response.content))
    print(f"AI: {response.content}")