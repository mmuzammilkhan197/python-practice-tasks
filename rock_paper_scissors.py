import random

emojis = {"r": "🛘", "p": "📃", "s": "✂️"}
choices = tuple(emojis.keys())


def get_user_choice():
    while True:
        user_choice = input("Rock, Paper, or Scissors? (r/p/s): ").lower()

        if user_choice in choices:
            return user_choice
        else:
            print("Invalid Choice!")


def display_choice(user_choice, computer_choice):
    print(f"You Choose: {emojis[user_choice]}")
    print(f"Computer Choose: {emojis[computer_choice]}")


def determine_winner(user_choice, computer_choice):
    match (user_choice, computer_choice):

        case (a, b) if a == b:
            print("Result: Draw!")

        case ("r", "s") | ("p", "r") | ("s", "p"):
            print("Result: You Win!")

        case _:
            print("Result: Computer Wins!")

def exit_game():
    choice = input("Do you want to quit the game? (y/n): ").lower()

    if choice == "y":
        print("Thanks for playing!")
        return True
    else:
        return False

def play_game():
    while True:
        user_choice = get_user_choice()

        computer_choice = random.choice(choices)

        display_choice(user_choice, computer_choice)

        determine_winner(user_choice, computer_choice)

        if exit_game():
            break


play_game()
