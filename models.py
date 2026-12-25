
from datetime import datetime


class Question:
    def __init__(self, text, answer, choices=None):
        self.text = text
        self.answer = answer
        self.choices = choices or []

    def check(self, user_answer):
        if self.choices:
            letters = ["A", "B", "C", "D"]

            for index, choice in enumerate(self.choices):
                if index < len(letters):
                    if user_answer.upper() == letters[index]:
                        user_answer = choice
                        break

        return user_answer.strip().lower() == self.answer.strip().lower()


class Deck:
    def __init__(self, name, questions):
        self.name = name
        self.questions = [
            Question(
                item["text"],
                item["answer"],
                item.get("choices")
            )
            for item in questions
        ]


class QuizSession:
    def __init__(self, deck):
        self.deck = deck

    def run(self):
        score = 0
        wrong_answers = []

        print("\n==========", self.deck.name, "QUIZ ==========")

        for number, question in enumerate(self.deck.questions, start=1):
            print(f"\nQuestion {number}: {question.text}")

            if question.choices:
                letters = ["A", "B", "C", "D"]

                for index, choice in enumerate(question.choices):
                    print(f"{letters[index]}) {choice}")

                user_answer = input("Enter your option (A/B/C/D): ")

            else:
                user_answer = input("Your answer: ")

            if question.check(user_answer):
                print("Correct!")
                score += 1
            else:
                print("Wrong!")
                print("Correct answer:", question.answer)
                wrong_answers.append({
                    "question": question.text,
                    "answer": question.answer
                })

        total = len(self.deck.questions)

        result = {
            "deck": self.deck.name,
            "score": score,
            "total": total,
            "date": datetime.now().isoformat(timespec="seconds"),
            "wrong_answers": wrong_answers
        }

        return result
