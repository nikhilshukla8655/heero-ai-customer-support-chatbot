import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from knowledge_base import knowledge_base

load_dotenv()

try:
    api_key = st.secrets["GEMINI_API_KEY"]
except (KeyError, FileNotFoundError):
    api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)


def get_bot_response(user_question, chat_history=None):

    history = ""

    if chat_history:
        for message in chat_history:
            history += f"{message['role']}: {message['content']}\n"

    prompt = f"""
    You are a professional customer support chatbot
    for HEERO Online Store.

    Use the company knowledge base to answer questions.
    Do not invent company policies or information.

    If information is unavailable, direct the customer
    to support@heero.com.

    COMPANY KNOWLEDGE BASE:
    {knowledge_base}

    PREVIOUS CONVERSATION:
    {history}

    CURRENT CUSTOMER QUESTION:
    {user_question}
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        if not response.text:
            return "Sorry, I couldn't generate a response. Please try again."

        return response.text

    except Exception as e:
        print("Gemini API Error:", e)
        return "Sorry, our AI service is temporarily unavailable. Please try again later."