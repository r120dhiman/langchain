from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate, load_prompt
#Prmpt builder function to create a structured prompt based on user input
def build_prompt(topic: str, length: str, style: str) -> str:
    prompt = f"""
You are an expert research assistant.

User Request:
- Topic: {topic}
- Desired Length: {length}
- Writing Style: {style}

Instructions:
1. Research the given topic deeply.
2. Match the response length exactly as requested (short / medium / long or word count if specified).
3. Follow the requested writing style strictly (e.g., academic, simple, professional, storytelling, bullet points, etc.).
4. Ensure clarity, structure, and accuracy.
5. If the topic is broad, break it into key subtopics.

Now generate the response.
"""
    return prompt

load_dotenv()
model=ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7, max_tokens=1000)



st.title("Rohit's Streamlit App")
st.header("Welcome to my Streamlit app! This is a simple interface to interact with the OpenAI API using LangChain.")
topic=st.text_input("Enter your topic:")
length=st.selectbox("Select desired length:", ["short", "medium", "long"])
style=st.selectbox("Select writing style:", ["academic", "simple", "professional", "storytelling", "bullet points"])
# input.onEnter(lambda: st.button("Send"))
user_prompt = load_prompt("topic_search_prompt.json")


if st.button("Send"):
    if not topic:
        st.warning("Please enter a topic before sending.")
    else:
        with st.spinner("Processing your request..."):
            # Static prompt for testing
            chain=user_prompt|model
            result = chain.invoke({"topic": topic, "length": length, "style": style})

        st.write("Response from OpenAI:")
        st.write(result.content)