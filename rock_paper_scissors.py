import random

emojis = {"r": "🛘", "p": "📃", "s": "✂️"}
choices = ("r", "p", "s")

while True:
    user_choice = input("Roch, Paper, or Scissors? (r/p/s): ").lower()
    if user_choice not in choices:
        print("Invalid Choice!")

    computer_choice = random.choice(choices)

    print(f"You Choose: {emojis[user_choice]}")
    print(f"Computer Choose: {emojis[computer_choice]}")

    match (user_choice, computer_choice):
        case (a, b) if a == b:
            print("Result: Draw!")

        case ("r", "s") | ("p", "r") | ("s", "p"):
            print("Result: You Win!")

        case _:
            print("Result: Computer Wins!")
