import os
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_groq import ChatGroq


def generate_ai_explanation(user_data: dict):

    # Load vector DB (same as before)
    embeddings = OllamaEmbeddings(model="mistral")

    db = Chroma(
        persist_directory="./chroma_db",
        embedding_function=embeddings
    )

    retriever = db.as_retriever()

    docs = retriever.invoke(
        "fitness weight loss calorie deficit bmi protein exercise"
    )

    knowledge_text = "\n".join([doc.page_content for doc in docs])

    # 🔥 Use Groq instead of Ollama
    llm = ChatGroq(
        model_name="llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY")
    )

    prompt = f"""
You are a friendly fitness coach.

User Data:
BMI: {user_data['bmi']}
TDEE: {user_data['tdee']}
Target Calories: {user_data['target_calories']}

Use this knowledge:
{knowledge_text}

Explain the user's fitness plan in simple motivating words.
Keep it short and beginner friendly.
"""

    response = llm.invoke(prompt)

    return response.content