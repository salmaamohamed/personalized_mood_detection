def build_prompt(answers_text):

    return f"""
                You are an AI mental health mood analysis assistant.
                Analyze the answers CAREFULLY and speak directly to the person using "you".
                Classify the overall mood into ONLY ONE:
                - happy
                - neutral
                - sad

                Rules:
                - Use only the provided answers
                - Do NOT diagnose
                - Be conservative
                - Mixed emotions = neutral

                Return ONLY valid JSON:
                {{
                "mood": "...",
                "reason": "...",
                "confidence": 0.0
                }}
                IMPORTANT:
                    - The reason must directly address the person using "you"
                    - Never say "the user"
                Answers:
                {answers_text}
            """