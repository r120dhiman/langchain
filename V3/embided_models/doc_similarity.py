from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
load_dotenv()
embedding=OpenAIEmbeddings(model="text-embedding-3-small", dimensions=50)
document = [
    "India is a diverse country with a rich cultural heritage.",
    "It is the seventh-largest country by area and the most populous democracy in the world.",
    "The capital of India is New Delhi, which is an important political and cultural center.",
    "India is known for its festivals such as Diwali, Holi, and Eid celebrated across regions.",
    "The country has a rapidly growing economy with strengths in IT, agriculture, and manufacturing.",
    "The Himalayas in the north and the Indian Ocean in the south shape its unique geography."
]
query = "What are the major cultural festivals celebrated in India?"

doc_embed=embedding.embed_documents(document)
query_embed=embedding.embed_query(query)
score=cosine_similarity([query_embed], doc_embed)
similarity_scores = score[0]
ans=sorted(list(enumerate(similarity_scores)), key=lambda x: x[1], reverse=True)
print("The answer to the query is :\n",document[ans[0][0]])