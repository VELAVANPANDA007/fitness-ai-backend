import os
from langchain_groq import ChatGroq


def generate_ai_explanation(user_data: dict):

    # Initialize Groq LLM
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

Explain the user's fitness plan in simple motivating words.
Keep it short and beginner friendly.
Give practical advice about diet, exercise, and consistency.
"""

    response = llm.invoke(prompt)

    return response.content