import json
import os


def calculate_rank(correct_answers):
    if correct_answers <= 2:
        return "Benchwarmer"

    elif correct_answers <= 5:
        return "Rising Player"

    elif correct_answers <= 8:
        return "Team Captain"

    else:
        return "Hall of Fame"


def save_score(result, filename):
    scoreboard = load_scoreboard(filename)

    scoreboard.append(result)

    with open(filename, "w") as file:
        json.dump(scoreboard, file, indent=4)


def load_scoreboard(filename):
    if not os.path.exists(filename):
        return []

    with open(filename, "r") as file:
        return json.load(file)


def display_scoreboard(scoreboard):
    if not scoreboard:
        print("No scores yet.")
        return

    print("\n=== Scoreboard ===")

    for entry in scoreboard:
        print(
            f"{entry['player']} | "
            f"Score: {entry['score']} | "
            f"Correct: {entry['correct_answers']}/{entry['total_questions']} | "
            f"Rank: {entry['rank']}"
        )