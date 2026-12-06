

import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables from .env
load_dotenv()

# Get Gemini API key from local .env or Streamlit Cloud secrets
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
    except Exception:
        api_key = None

# Initialize Gemini client
client = genai.Client(api_key=api_key)


def get_ai_response(messages):
    """
    Generate an AI response using Google Gemini.
    """

    try:
        contents = []
        system_instruction = None

        for message in messages:
            role = message["role"]
            content = message["content"]

            if role == "system":
                system_instruction = content
                continue

            # Gemini uses "model" instead of "assistant"
            if role == "assistant":
                role = "model"

            contents.append(
                types.Content(
                    role=role,
                    parts=[types.Part.from_text(text=content)]
                )
            )

        config = types.GenerateContentConfig(
            system_instruction=system_instruction
        ) if system_instruction else None

        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=contents,
            config=config
        )

        return response.text
    
    except Exception as e:
        error_message = str(e)

        if "503" in error_message or "UNAVAILABLE" in error_message:
            return (
                "⚠️ Gemini is currently experiencing high demand. "
                "Please wait a little and try again."
            )

        elif "429" in error_message or "RESOURCE_EXHAUSTED" in error_message:
            return (
                "⚠️ Gemini API usage limit reached. "
                "Please try again later."
            )

        elif "401" in error_message or "UNAUTHENTICATED" in error_message:
            return (
                "⚠️ API authentication failed. "
                "Please check your Gemini API key."
            )

        else:
            return f"⚠️ Something went wrong: {error_message}"
