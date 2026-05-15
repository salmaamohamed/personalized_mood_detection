from dotenv import load_dotenv
import os
from google import genai
from google.genai import types
import json


load_dotenv()
key_token = os.getenv('GEMINI_API_KEY')

client = genai.Client(api_key=key_token)


def call_gemini(prompt, temperature=0.5):

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite-preview",
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=temperature
        )
    )

    cleaned = response.text.strip()

    if cleaned.startswith("```json"):
        cleaned = cleaned.replace("```json", "")
        cleaned = cleaned.replace("```", "")
        cleaned = cleaned.strip()

    return json.loads(cleaned)