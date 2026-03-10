import os
from langchain_groq import ChatGroq


def generate_ai_explanation(user_data: dict):

    bmi = user_data.get("bmi", "unknown")
    tdee = user_data.get("tdee", "unknown")
    target_calories = user_data.get("target_calories", "unknown")

    llm = ChatGroq(
        model_name="llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY")
    )

    prompt = f"""
You are a friendly fitness coach.

User Data:
BMI: {bmi}
TDEE: {tdee}
Target Calories: {target_calories}

Explain the user's fitness plan in simple motivating words.
Keep it short and beginner friendly.
"""

    response = llm.invoke(prompt)

    return response.content