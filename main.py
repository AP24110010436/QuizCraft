
from models import Deck, QuizSession
from storage import (
    load_decks,
    save_result,
    get_player_stats,
    save_deck
)
from api import fetch_questions


def main():
    print("\n================================")
    print("       WELCOME TO QUIZCRAFT")
    print("================================")

    player_name = input("\nEnter your name: ").strip()

    while not player_name:
        print("Name cannot be empty.")
        player_name = input("Enter your name: ").strip()

    deck_data = load_decks()

    decks = {}

    for deck_name, questions in deck_data.items():
        decks[deck_name] = Deck(deck_name, questions)

    selected_deck = None

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Choose Local Deck")
        print("2. Play Local Quiz")
        print("3. View My Stats")
        print("4. Online Quiz")
        print("5. Quit")

        choice = input("\nEnter your choice: ").strip()

        # LOCAL DECK SELECTION
        if choice == "1":

            if not decks:
                print("No local decks available.")
                continue

            print("\nAvailable Decks:")

            deck_names = list(decks.keys())

            for index, name in enumerate(deck_names, start=1):
                print(f"{index}. {name}")

            try:
                number = int(input("Choose a deck number: "))

                if 1 <= number <= len(deck_names):
                    selected_deck = decks[deck_names[number - 1]]
                    print("Selected deck:", selected_deck.name)
                else:
                    print("Invalid deck number.")

            except ValueError:
                print("Please enter a valid number.")

        # PLAY LOCAL QUIZ
        elif choice == "2":

            if selected_deck is None:
                print("Please choose a local deck first!")
                continue

            session = QuizSession(selected_deck)
            result = session.run()

            save_result(player_name, result)

            percentage = (
                result["score"] / result["total"] * 100
                if result["total"] > 0 else 0
            )

            print("\n========== QUIZ RESULTS ==========")
            print("Player:", player_name)
            print("Deck:", result["deck"])
            print("Total questions:", result["total"])
            print("Correct answers:", result["score"])
            print("Wrong answers:", result["total"] - result["score"])
            print("Percentage:", round(percentage, 2), "%")
            print("Result saved successfully!")

        # VIEW STATISTICS
        elif choice == "3":

            stats = get_player_stats(player_name)

            print("\n========== MY STATISTICS ==========")
            print("Player:", player_name)

            if not stats:
                print("You have not played any quizzes yet.")

            else:
                for deck_name, data in stats.items():
                    print("\nDeck:", deck_name)
                    print("Total attempts:", data["attempts"])
                    print(
                        "Best score:",
                        f'{data["best_score"]}/{data["best_total"]}'
                    )
                    print(
                        "Best percentage:",
                        f'{data["best_percentage"]}%'
                    )

        # ONLINE QUIZ
        elif choice == "4":

            print("\n========== ONLINE QUIZ ==========")

            try:
                amount = int(input("Number of questions (5-10): "))

                if amount < 5 or amount > 10:
                    print("Please enter between 5 and 10.")
                    continue

            except ValueError:
                print("Please enter a valid number.")
                continue

            print("\nChoose Difficulty:")
            print("1. Easy")
            print("2. Medium")
            print("3. Hard")
            print("4. Any")

            difficulty_choice = input("Enter choice: ").strip()

            difficulties = {
                "1": "easy",
                "2": "medium",
                "3": "hard",
                "4": "any"
            }

            difficulty = difficulties.get(difficulty_choice)

            if difficulty is None:
                print("Invalid difficulty choice.")
                continue

            print("\nFetching online questions...")

            questions = fetch_questions(amount, difficulty)

            if not questions:
                print("\nOnline quiz unavailable.")
                print("You can still play your local quizzes.")
                continue

            online_deck = Deck(
                "Online Quiz",
                [
                    {
                        "text": q.text,
                        "answer": q.answer,
                        "choices": q.choices
                    }
                    for q in questions
                ]
            )

            print("\nQuestions loaded successfully!")

            session = QuizSession(online_deck)
            result = session.run()

            save_result(player_name, result)

            percentage = (
                result["score"] / result["total"] * 100
                if result["total"] > 0 else 0
            )

            print("\n========== ONLINE QUIZ RESULTS ==========")
            print("Player:", player_name)
            print("Total questions:", result["total"])
            print("Correct answers:", result["score"])
            print("Wrong answers:", result["total"] - result["score"])
            print("Percentage:", round(percentage, 2), "%")
            print("Result saved successfully!")

            save_choice = input(
                "\nDo you want to save this online quiz as a deck? (yes/no): "
            ).strip().lower()

            if save_choice == "yes":

                deck_name = input("Enter a name for your new deck: ").strip()

                if not deck_name:
                    print("Deck name cannot be empty.")

                elif deck_name in decks:
                    print("A deck with this name already exists.")

                else:
                    if save_deck(deck_name, questions):
                        decks[deck_name] = Deck(
                            deck_name,
                            [
                                {
                                    "text": q.text,
                                    "answer": q.answer,
                                    "choices": q.choices
                                }
                                for q in questions
                            ]
                        )


        # QUIT
        elif choice == "5":

            print("\nThank you for playing QuizCraft!")
            print("Goodbye,", player_name)
            break

        else:
            print("Invalid choice. Please select 1, 2, 3, 4 or 5.")


if __name__ == "__main__":
    main()
