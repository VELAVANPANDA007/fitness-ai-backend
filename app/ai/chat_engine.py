import os
from langchain_groq import ChatGroq


def chat_with_coach(user_message: str):
    """
    Conversational AI fitness coach using Groq
    """

    # Initialize Groq LLM
    llm = ChatGroq(
        model_name="llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY")
    )

    # FitBuddy personality prompt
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

Reply format:
1) Start with a short friendly sentence
2) Give 3–5 bullet point tips
3) End with a motivational line
4) Keep response under 120 words
"""

    # Generate response
    response = llm.invoke(prompt)

    return response.content