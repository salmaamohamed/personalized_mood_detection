import google.generativeai as genai
import json

model = genai.GenerativeModel(
    "gemini-3.1-flash-lite-preview",   
    generation_config={
        "temperature": 0.8
    }
)

def generate_questions(history, trend):

    prompt = f"""
                You are a mental health assistant creating personalized daily check-in questions.

                Recent mood history:
                {json.dumps(history[-5:], indent=2)}

                Current emotional trend:
                {trend}

                Task:
                Generate EXACTLY 5 personalized multiple-choice questions.

                IMPORTANT RULES:
                - Talk directly to the person using "you"
                - Questions must sound natural and emotionally supportive
                - Questions must be SHORT
                - Questions must NOT sound robotic or clinical
                - Questions should relate to mood, energy, sleep, stress, focus, or social feelings
                - Each question MUST have exactly 3 answer choices
                - Keep answer choices short
                - Avoid repeating previous questions
                - Return ONLY valid JSON
                - Avoid repeating question styles from previous sessions.
                - Use different emotional tones and wording each time.

                Required format:

                {{
                "questions": [
                    {{
                    "question": "...",
                    "options": [
                        "...",
                        "...",
                        "...",
                        "...",
                        "..."
                    ]
                    }}
                ]
                }}
            """

    response = model.generate_content(prompt)

    try:

        cleaned = response.text.strip()

        if cleaned.startswith("```json"):
            cleaned = cleaned.replace("```json", "").replace("```", "").strip()

        return json.loads(cleaned)

    except:

        return {
            "questions": [
                "How have you been feeling today?",
                "Did anything affect your mood recently?",
                "How is your energy level today?"
            ]
        }