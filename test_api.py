
from api import fetch_questions

questions = fetch_questions(
    amount=5,
    difficulty="easy"
)

if questions:

    print("\n===== ONLINE QUESTIONS =====")

    for number, question in enumerate(questions, start=1):

        print(f"\nQuestion {number}: {question.text}")

        for index, choice in enumerate(question.choices):
            print(f"{chr(65 + index)}) {choice}")

        print("Correct Answer:", question.answer)

else:
    print("Could not fetch questions.")
