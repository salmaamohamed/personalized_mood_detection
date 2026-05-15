# import json
# from mood_classifier import classify_mood
# from memory_store import add_session
# from trend_analyzer import analyze_trend
# from question_generator import generate_questions


# with open("example_backend_response.json", "r") as f:
#     backend_data = json.load(f)

# session = backend_data["data"][0]

# # STEP 1 → classify mood
# mood_result = classify_mood(session)

# # STEP 2 → save session
# saved_memory = add_session({
#     "session_id": session["_id"],
#     "mood": mood_result["mood"],
#     "confidence": mood_result["confidence"]
# })

# # STEP 3 → trend analysis
# trend = analyze_trend(saved_memory["history"])

# # STEP 4 → personalized questions
# questions = generate_questions(
#     saved_memory["history"],
#     trend
# )

# # FINAL OUTPUT
# final_result = {
#     "mood": mood_result["mood"],
#     "reason": mood_result["reason"],
#     "confidence": mood_result["confidence"],
#     "trend": trend,
#     "generatedQuestions": questions["questions"]
# }


# print(json.dumps(final_result, indent=2))


import json

from mood_classifier import classify_mood
from question_generator import generate_questions


with open("example_backend_response.json", "r") as f:
    data = json.load(f)


data = data["data"]

user_id = data["userId"]
answers = data["answers"]


# STEP 1 → mood analysis
mood_result = classify_mood(answers)


# STEP 2 → personalized questions
questions_result = generate_questions(
    mood_result["mood"]
)


# FINAL OUTPUT
final_result = {
    "userId": user_id,
    "mood": mood_result["mood"],
    "reason": mood_result["reason"],
    "confidence": mood_result["confidence"],
    "generatedQuestions": questions_result["questions"]
}


print(json.dumps(final_result, indent=2))