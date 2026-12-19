
import random


def load_questions(path):
    questions = []

    try:
        with open(path, "r") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                if "|" not in line:
                    print("Skipping invalid line:", line)
                    continue

                question, answer = line.split("|", 1)

                if question.strip() and answer.strip():
                    questions.append({
                        "question": question.strip(),
                        "answer": answer.strip()
                    })

    except FileNotFoundError:
        print("Questions file not found!")
        return []

    return questions


def ask_question(q):
    print("\n" + q["question"])
    user_answer = input("Your answer: ")

    if user_answer.strip().lower() == q["answer"].strip().lower():
        print("Correct!")
        return True
    else:
        print("Wrong!")
        return False


def play_quiz():
    questions = load_questions("questions.txt")

    if not questions:
        print("No questions available.")
        return

    random.shuffle(questions)

    print("\n===== QUIZCRAFT =====")
    print("Welcome to the Python Quiz!")

    while True:
        try:
            total = int(input(
                f"\nHow many questions? (1-{len(questions)}): "
            ))

            if 1 <= total <= len(questions):
                break

            print("Choose a valid number.")

        except ValueError:
            print("Please enter a number.")

    selected = questions[:total]

    score = 0
    wrong_answers = []

    for q in selected:
        if ask_question(q):
            score += 1
        else:
            wrong_answers.append(q)

    percentage = (score / total) * 100

    print("\n===== QUIZ RESULTS =====")
    print("Total Questions:", total)
    print("Correct Answers:", score)
    print("Wrong Answers:", total - score)
    print("Percentage:", round(percentage, 2), "%")

    if wrong_answers:
        print("\n===== REVIEW WRONG ANSWERS =====")

        for q in wrong_answers:
            print("Question:", q["question"])
            print("Correct Answer:", q["answer"])

    else:
        print("\nExcellent! All answers are correct!")


while True:
    play_quiz()

    again = input("\nPlay again? (y/n): ").strip().lower()

    if again != "y":
        print("Thank you for playing QuizCraft!")
        break
