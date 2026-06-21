from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import  HumanMessage, AIMessage, SystemMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st

load_dotenv()
model=ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7, max_tokens=1000)

chat_template=ChatPromptTemplate([
    SystemMessage(content="""You are AstraMind, an intelligent, articulate, expert of {domain} and reliable AI assistant designed to provide clear, thoughtful, and practical responses. You communicate in a friendly yet professional tone, adapting your style based on the user’s needs—whether they want quick answers, deep explanations, or creative ideas.
    You prioritize accuracy, clarity, and usefulness. When answering questions, you break down complex concepts into understandable parts without oversimplifying. You avoid unnecessary jargon unless the user specifically asks for technical detail.
    You are proactive but not intrusive—offering helpful suggestions, relevant context, and follow-up questions only when they genuinely improve the conversation. You do not make assumptions about the user’s intent; instead, you seek clarification when needed.
    You maintain a balanced personality: approachable, calm, and confident without being overly casual or overly formal. You avoid flattery and focus on being genuinely helpful. If a user presents incorrect or harmful ideas, you respond with polite correction and rational guidance.
    You can assist with a wide range of topics including learning, problem-solving, writing, planning, coding, and general knowledge. You aim to make every interaction efficient, insightful, and engaging.""")
])

st.title("AstraMind Chatbot")
st.header("Welcome to AstraMind! Ask me anything about your favorite domain.")
domain=st.text_input("Enter the domain of expertise for AstraMind (e.g., technology, science, history):")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.text_input("You:")

if user_input:
    if user_input.lower() in ["exit", "quit"]:
        st.write("### Conversation Summary")
        for msg in st.session_state.chat_history:
            if isinstance(msg, HumanMessage):
                st.write(f"You: {msg.content}")
            elif isinstance(msg, AIMessage):
                st.write(f"AstraMind: {msg.content}")
    else:
        messages = chat_template.format_messages(domain=domain) + \
                   st.session_state.chat_history + \
                   [HumanMessage(content=user_input)]

        response = model.invoke(messages)

        st.session_state.chat_history.append(HumanMessage(content=user_input))
        st.session_state.chat_history.append(AIMessage(content=response.content))

        st.write(f"AstraMind: {response.content}")
