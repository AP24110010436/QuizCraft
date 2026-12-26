
import requests
import html
import random

from models import Question


API_URL = "https://opentdb.com/api.php"


def fetch_questions(amount, difficulty=None):

    params = {
        "amount": amount,
        "type": "multiple"
    }

    if difficulty and difficulty != "any":
        params["difficulty"] = difficulty

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        response_code = data.get("response_code")

        if response_code != 0:
            messages = {
                1: "Not enough questions available.",
                2: "Invalid API parameters.",
                3: "Session token not found.",
                4: "All questions exhausted.",
                5: "API rate limit reached."
            }

            print(messages.get(
                response_code,
                "Unexpected API response."
            ))

            return None

        questions = []

        for item in data["results"]:

            question_text = html.unescape(
                item["question"]
            )

            correct_answer = html.unescape(
                item["correct_answer"]
            )

            incorrect_answers = [
                html.unescape(answer)
                for answer in item["incorrect_answers"]
            ]

            choices = incorrect_answers + [correct_answer]

            random.shuffle(choices)

            question = Question(
                question_text,
                correct_answer,
                choices
            )

            questions.append(question)

        return questions

    except requests.Timeout:
        print("Request timed out. Please try again.")

    except requests.ConnectionError:
        print("No internet connection. Check your network.")

    except requests.RequestException as error:
        print("API request failed:", error)

    except (ValueError, KeyError, TypeError):
        print("Unexpected data received from the API.")

    return None
