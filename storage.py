
import json
import os


DECKS_FILE = "decks.json"
PROGRESS_FILE = "progress.json"


# Load all quiz decks from JSON
def load_decks():
    try:
        with open(DECKS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print("Error: decks.json file not found!")
        return {}

    except json.JSONDecodeError:
        print("Error: Invalid JSON format in decks.json!")
        return {}


# Load player progress
def load_progress():
    if not os.path.exists(PROGRESS_FILE):
        save_progress({})
        return {}

    try:
        with open(PROGRESS_FILE, "r", encoding="utf-8") as file:
            progress = json.load(file)

            if isinstance(progress, dict):
                return progress

            print("Invalid progress data. Starting fresh.")
            return {}

    except json.JSONDecodeError:
        print("Progress file is corrupted. Starting fresh.")
        return {}


# Save progress into JSON
def save_progress(progress):
    with open(PROGRESS_FILE, "w", encoding="utf-8") as file:
        json.dump(progress, file, indent=4)


# Save one quiz result for a player
def save_result(player_name, result):
    progress = load_progress()

    if player_name not in progress:
        progress[player_name] = {}

    deck_name = result["deck"]

    if deck_name not in progress[player_name]:
        progress[player_name][deck_name] = []

    progress[player_name][deck_name].append(result)

    save_progress(progress)


# Get attempts and best score for each deck
def get_player_stats(player_name):
    progress = load_progress()

    player_data = progress.get(player_name, {})

    stats = {}

    for deck_name, attempts in player_data.items():

        if not attempts:
            continue

        best_attempt = max(
            attempts,
            key=lambda attempt: (
                attempt["score"] / attempt["total"]
                if attempt["total"] > 0 else 0
            )
        )

        best_percentage = (
            best_attempt["score"] / best_attempt["total"] * 100
            if best_attempt["total"] > 0 else 0
        )

        stats[deck_name] = {
            "attempts": len(attempts),
            "best_score": best_attempt["score"],
            "best_total": best_attempt["total"],
            "best_percentage": round(best_percentage, 2)
        }

    return stats

# Save online questions as a new local deck
def save_deck(deck_name, questions):

    decks = load_decks()

    if deck_name in decks:
        print("A deck with this name already exists!")
        return False

    decks[deck_name] = []

    for question in questions:
        decks[deck_name].append({
            "text": question.text,
            "answer": question.answer,
            "choices": question.choices
        })

    with open(DECKS_FILE, "w", encoding="utf-8") as file:
        json.dump(decks, file, indent=4)

    print("Online quiz saved as a new deck successfully!")
    return True
