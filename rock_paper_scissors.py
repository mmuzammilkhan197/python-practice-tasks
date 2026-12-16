import random

emojis = {"r": "🛘", "p": "📃", "s": "✂️"}
choices = ("r", "p", "s")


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


def play_game():
    while True:
        user_choice = get_user_choice()

        computer_choice = random.choice(choices)

        display_choice(user_choice, computer_choice)

        determine_winner(user_choice, computer_choice)


play_game()
