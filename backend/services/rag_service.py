from langchain_google_genai import ChatGoogleGenerativeAI
from services.vector_store import search_vector_store
import os

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.3
)


def answer_question(question: str) -> dict:
    docs = search_vector_store(question)

    if not docs:
        return {
            "answer": "I could not find relevant information in the active content.",
            "source": None
        }

    context = "\n\n".join(doc.page_content for doc in docs)

    metadata = docs[0].metadata  

    prompt = f"""
You are an academic tutor.

Answer the question ONLY using the context below.
If the answer is not in the context, say you don't know.

Context:
{context}

Question:
{question}

Answer:
"""

    response = llm.invoke(prompt)

    return {
        "answer": response.content,
        "source": metadata
    }
