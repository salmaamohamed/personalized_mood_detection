from prompt_builder import build_mood_prompt
from gemini_client import call_gemini


def classify_mood(answers):

    formatted_answers = "\n".join([
        f"Question: {a['question']} | Answer: {a['answer']}"
        for a in answers
    ])

    prompt = build_mood_prompt(formatted_answers)

    result = call_gemini(prompt)

    return result