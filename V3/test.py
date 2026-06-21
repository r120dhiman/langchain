

import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage

# ---- Page Config ----
st.set_page_config(page_title="Chat App", page_icon="🤖")
st.title("Chat with OpenAI (LangChain)")

# ---- Sidebar for API Key ----
api_key = st.sidebar.text_input("Enter OpenAI API Key", type="password")

# ---- Initialize Model ----
def get_llm(api_key):
    return ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.7,
        openai_api_key=api_key
    )

# ---- Chat History ----
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---- User Input ----
user_input = st.chat_input("Ask something...")

if user_input and api_key:
    llm = get_llm(api_key)

    # Add user message to history
    st.session_state.messages.append(("user", user_input))

    # Prepare messages for LLM
    messages = [SystemMessage(content="You are a helpful assistant.")]
    for role, msg in st.session_state.messages:
        if role == "user":
            messages.append(HumanMessage(content=msg))
        else:
            messages.append(SystemMessage(content=msg))

    # Get response
    response = llm.invoke(messages)

    # Store assistant response
    st.session_state.messages.append(("assistant", response.content))

# ---- Display Chat ----
for role, msg in st.session_state.messages:
    with st.chat_message(role):
        st.write(msg)

# ---- Warning ----
if not api_key:
    st.warning("Please enter your OpenAI API key in the sidebar.")