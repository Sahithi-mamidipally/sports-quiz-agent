import os
import json
import re

from dotenv import load_dotenv
from openai import OpenAI

try:
    from src.search import retrieve_context
except ModuleNotFoundError:
    from search import retrieve_context

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)


def extract_json(text):
    """
    Extract valid JSON from the LLM response.
    Handles:
      - Plain JSON
      - Markdown code blocks
      - Extra text before/after JSON
    """

    if text is None:
        return []

    text = text.strip()

    text = text.replace("```json", "")
    text = text.replace("```", "")
    text = text.strip()

    # Try parsing directly
    try:
        obj = json.loads(text)

        if isinstance(obj, list):
            return obj

        if isinstance(obj, dict):

            if "questions" in obj:
                return obj["questions"]

            if "quiz" in obj:
                return obj["quiz"]

    except Exception:
        pass

    # Try extracting JSON array
    match = re.search(r"\[[\s\S]*\]", text)

    if match:
        try:
            return json.loads(match.group())
        except Exception:
            pass

    # Try extracting JSON object
    match = re.search(r"\{[\s\S]*\}", text)

    if match:

        try:

            obj = json.loads(match.group())

            if "questions" in obj:
                return obj["questions"]

            if "quiz" in obj:
                return obj["quiz"]

        except Exception:
            pass

    return []


def generate_quiz(sport, difficulty):

    context = retrieve_context(sport)

    prompt = f"""
You are an expert Sports Quiz Generator.

Your task is to generate EXACTLY 5 UNIQUE multiple choice questions.

Sport:
{sport}

Difficulty:
{difficulty}

Knowledge Base:
{context}

IMPORTANT RULES

1. Generate exactly 5 questions.

2. Every question must be unique.

3. Every question must belong to the selected sport.

4. Difficulty should match the selected level.

5. Every question has exactly four options.

6. Options must use keys:
A
B
C
D

7. Exactly one answer is correct.

8. Explanation must be short (less than 40 words).

9. Return ONLY VALID JSON.

10. Do NOT use markdown.

11. Do NOT use ```.

12. No introduction.

13. No conclusion.

14. Output must begin with [

Example:

[
  {{
    "question":"Who won the ICC Cricket World Cup in 2011?",
    "options": {{
      "A":"India",
      "B":"Australia",
      "C":"England",
      "D":"Pakistan"
    }},
    "correct_answer":"A",
    "explanation":"India defeated Sri Lanka to win the 2011 ICC Cricket World Cup."
  }}
]
"""

    try:

        response = client.chat.completions.create(

            model="openai/gpt-oss-20b:free",

            temperature=0.4,

            messages=[
                {
                    "role": "system",
                    "content": "Return ONLY valid JSON."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        text = response.choices[0].message.content

        print("\n================ MODEL RESPONSE ================\n")
        print(text)
        print("\n===============================================\n")

        quiz = extract_json(text)


                # -------------------------------
        # Validate quiz
        # -------------------------------

        if not isinstance(quiz, list):
            raise Exception("Quiz is not a list.")

        if len(quiz) != 5:
            raise Exception(f"Expected 5 questions but received {len(quiz)}.")

        for q in quiz:

            if not isinstance(q, dict):
                raise Exception("Question is not a JSON object.")

            required = [
                "question",
                "options",
                "correct_answer",
                "explanation"
            ]

            for field in required:
                if field not in q:
                    raise Exception(f"Missing field: {field}")

            if not isinstance(q["options"], dict):
                raise Exception("Options must be a dictionary.")

            for option in ["A", "B", "C", "D"]:
                if option not in q["options"]:
                    raise Exception(f"Missing option {option}")

        return quiz

    except Exception as e:

        print("\nGenerator Error:")
        print(e)

        # ---------------------------------------
        # Fallback Quiz
        # ---------------------------------------

        return [
            {
                "question": f"Sample {sport} Question {i+1}",
                "options": {
                    "A": "Option A",
                    "B": "Option B",
                    "C": "Option C",
                    "D": "Option D"
                },
                "correct_answer": "A",
                "explanation": "Unable to generate quiz from the AI model. This is a fallback question."
            }
            for i in range(5)
        ]


if __name__ == "__main__":

    quiz = generate_quiz("Cricket", "Medium")

    print(json.dumps(quiz, indent=4))