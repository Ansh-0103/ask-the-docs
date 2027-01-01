import os

from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()


def get_api_key():
    key = os.environ.get("GEMINI_API_KEY")
    if key:
        return key
    try:
        import streamlit as st
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        return None


client = genai.Client(api_key=get_api_key())

MODELS = [
    "gemini-3.6-flash",
    "gemini-3.5-flash",
    "gemini-3.5-flash-lite",
    "gemini-3.1-flash-lite",
    "gemini-3.7-flash",
]


def ask(prompt):
    for model in MODELS:
        try:
            response = client.models.generate_content(model=model, contents=prompt)
            return response.text
        except errors.APIError as e:
            print("Model", model, "failed with code", e.code)
    return "All models failed. Try again later."