from langchain_core.prompts import PromptTemplate


topic_search_prompt=PromptTemplate(
    input_variables=["topic", "length", "style"],
    template="""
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

Now generate the response.""",
validate_template=True
)


topic_search_prompt.save("topic_search_prompt.json")