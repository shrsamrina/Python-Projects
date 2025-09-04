# rock paper scissor game (r/p/s)

import random

emojis = {"r": "🪨", "s": "✂️", "p": "📄"}
choice = tuple(emojis.keys())


def get_user_choice():
    while True:
        user_choice = input("Enter r/p/s: ").lower()
        if user_choice in choice:
            return user_choice
        else:
            print("Invalid choice")


while True:
    user_choice = get_user_choice()

    # computer will generate a random input too
    computer_choice = random.choice(choice)
    print(f"Computer chose {emojis[computer_choice]}")
    print(f"You chose {emojis[user_choice]}")

    if user_choice == computer_choice:
        print("Tie!")

    elif (
        (user_choice == "s" and computer_choice == "r")
        or (user_choice == "p" and computer_choice == "s")
        or (user_choice == "r" and computer_choice == "p")
    ):
        print("Computer wins!")

    else:
        print("You win!")

    play_again = input("Would you like to continue? (y/n): ").lower()
    if play_again == "n":
        print("Thank you for playing")
        break
