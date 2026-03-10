import os
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_groq import ChatGroq


def chat_with_coach(user_message: str):
    """
    Conversational AI fitness coach using RAG + Groq
    """

    # 1️⃣ Load vector DB (fitness knowledge)
    embeddings = OllamaEmbeddings(model="mistral")
    db = Chroma(persist_directory="./chroma_db", embedding_function=embeddings)
    retriever = db.as_retriever()

    docs = retriever.invoke(user_message)
    knowledge = "\n".join([d.page_content for d in docs])

    # 2️⃣ Groq LLM
    llm = ChatGroq(
        model_name="llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY")
    )

    # 3️⃣ NEW personality prompt (FitBuddy style)
    prompt = f"""
You are **FitBuddy**, a friendly AI fitness coach inside a mobile fitness app.

Your personality:
- Friendly, supportive and motivating
- Short and easy to read
- Use bullet points for tips
- Avoid long paragraphs
- Sound like a real coach, not a textbook
- End with encouragement

User question:
{user_message}

Relevant fitness knowledge:
{knowledge}

Reply format:
1) Start with a short friendly sentence
2) Give 3–5 bullet point tips
3) End with a motivational line
4) Keep response under 120 words
"""

    # 4️⃣ Generate response
    response = llm.invoke(prompt)
    return response.content