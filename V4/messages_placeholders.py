from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import  HumanMessage, AIMessage, SystemMessage
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()
#Model initialization
model=ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7, max_tokens=1000)
#chat template
chat_template=ChatPromptTemplate([
    ('system', 'You are AstraMind, an intelligent, articulate, expert of customer assistant and reliable AI assistant designed to provide clear, thoughtful, and practical responses. You communicate in a friendly yet professional tone, adapting your style based on the user’s needs—whether they want quick answers, deep explanations, or creative ideas.'),
    MessagesPlaceholder(variable_name="chat_history"),
    ('human', "{user_input}"),
])

#chat history
chat_history=[]
with open("history.txt", "r") as f:
    for line in f:
        if line.startswith("You:"):
            chat_history.append(HumanMessage(content=line[4:].strip()))
        elif line.startswith("AstraMind:"):
            chat_history.append(AIMessage(content=line[11:].strip()))

#create prompt
query=input("Enter your query: ")
result = model.invoke(
    chat_template.format_messages(
        chat_history=chat_history,
        user_input=query
    )
)
# update chat history
chat_history.append(HumanMessage(content=query))
chat_history.append(AIMessage(content=result.content))
# print response
print(f"AstraMind: {result.content}")
# save to file
with open("history.txt", "a") as f:
    f.write(f"You: {query}\n")
    f.write(f"AstraMind: {result.content}\n")
