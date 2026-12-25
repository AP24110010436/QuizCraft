
from models import Deck, QuizSession
from storage import (
    load_decks,
    save_result,
    get_player_stats
)


def main():
    print("\n================================")
    print("       WELCOME TO QUIZCRAFT")
    print("================================")

    player_name = input("\nEnter your name: ").strip()

    while not player_name:
        print("Name cannot be empty.")
        player_name = input("Enter your name: ").strip()

    deck_data = load_decks()

    if not deck_data:
        print("No quiz decks available.")
        return

    decks = {}

    for deck_name, questions in deck_data.items():
        decks[deck_name] = Deck(deck_name, questions)

    selected_deck = None

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Choose Deck")
        print("2. Play Quiz")
        print("3. View My Stats")
        print("4. Quit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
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

        elif choice == "2":
            if selected_deck is None:
                print("Please choose a deck first!")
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

        elif choice == "4":
            print("\nThank you for playing QuizCraft!")
            print("Goodbye,", player_name)
            break

        else:
            print("Invalid choice. Please select 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
