import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

st.secrets.get("GROQ_API_KEY")

if not API_KEY:
    raise ValueError("Groq API key not found. Check your .env file.")

client = Groq(api_key=API_KEY)


def get_ai_response(user_message):

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": """
                You are SkillBridge, a friendly AI career mentor.
                Help college students with:
                - Career guidance
                - Technical skills
                - Resume improvement
                - Internships
                - Learning roadmaps

                Give simple, practical and helpful answers.
                """
            },
            {
                "role": "user",
                "content": user_message
            }
        ]
    )

    return response.choices[0].message.content