import google.generativeai as genai
import json
from dotenv import load_dotenv
import os


load_dotenv()
key_token = os.getenv('GEMINI_API_KEY')


genai.configure(api_key=key_token)
model = genai.GenerativeModel(
    "gemini-3.1-flash-lite-preview",   
    generation_config={
        "temperature": 0.4
    }
)

def call_gemini(prompt):
    response = model.generate_content(prompt)

    try:
        cleaned = response.text.strip()
        if cleaned.startswith("```json"):
            cleaned = cleaned.replace("```json", "").replace("```", "").strip()

        return json.loads(cleaned)

    except Exception as e:
        return {
            "mood": "neutral",
            "reason": f"Parsing error: {str(e)}",
            "confidence": 0.5
        }