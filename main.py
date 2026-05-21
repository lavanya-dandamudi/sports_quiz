from scoreboard import load_scoreboard, display_scoreboard
from utils import get_valid_menu_choice


def show_menu():
    print("\n=== Sports Quiz ===")
    print("1. Start quiz")
    print("2. View scoreboard")
    print("3. Exit")


def main():
    while True:
        show_menu()

        choice = get_valid_menu_choice()

        if choice == "1":
            print("Quiz logic will be added by QA1.")

        elif choice == "2":
            scores = load_scoreboard("scoreboard.json")
            display_scoreboard(scores)

        elif choice == "3":
            print("Goodbye!")
            break


main()