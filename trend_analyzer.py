def mood_score(mood):
    scores = {
        "happy": 1,
        "neutral": 0,
        "sad": -1
    }
    return scores.get(mood, 0)

def analyze_trend(history):
    if len(history) < 2:
        return {
            "trend": "stable",
            "average_score": 0
        }
    recent = history[-5:]

    values = [
        mood_score(h["mood"])
        for h in recent
    ]
    avg = sum(values) / len(values)

    if avg > 0.3:
        trend = "improving"
    elif avg < -0.3:
        trend = "declining"
    else:
        trend = "stable"
    return {
        "trend": trend,
        "average_score": round(avg, 2)
    }