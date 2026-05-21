def get_valid_menu_choice():
    while True:
        choice = input("Enter your choice: ")

        if choice in ["1", "2", "3"]:
            return choice

        else:
            print("Invalid input. Please enter 1, 2, or 3.")