from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

from mood_classifier import classify_mood
from question_generator import generate_questions


app = FastAPI()


# =========================
# Models
# =========================

class Answer(BaseModel):
    questionId: str
    question: str
    answer: str


class InnerData(BaseModel):
    userId: str
    answers: List[Answer]


class RequestData(BaseModel):
    status: int
    data: InnerData

# =========================
# Routes
# =========================

@app.get("/")
def home():

    return {
        "message": "Mental Health AI API Running"
    }


@app.post("/analyze")
def analyze(data: RequestData):

    user_id = data.data.userId

    answers = [
        answer.dict()
        for answer in data.data.answers
    ]
    

    # STEP 1 → mood analysis
    mood_result = classify_mood(answers)

    # STEP 2 → generate personalized questions
    questions_result = generate_questions(
        mood_result["mood"]
    )

    # FINAL RESPONSE
    return {
        "userId": user_id,
        "mood": mood_result["mood"],
        "reason": mood_result["reason"],
        "confidence": mood_result["confidence"],
        "generatedQuestions": questions_result["questions"]
    }