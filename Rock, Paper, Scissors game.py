import random

emojis = {"r": "🪨", "p": "📃", "s": "✂️"}
choices = ("r", "p", "s")

while True:
    user_choice = input("Rock, paper or scissors? (r/p/s): ").lower()
    if user_choice not in choices:
        print("Invalid choice!")
        continue

    computer_choice = random.choice(choices)

    print(f"You chose {emojis[user_choice]}")
    print(f"The Computer chose {emojis[computer_choice]}")

    if user_choice == computer_choice:
        print("Tie!")
    elif (
    (user_choice == "r" and computer_choice == "s") or 
    (user_choice == "p" and computer_choice == "r") or 
    (user_choice == "s" and computer_choice == "p")):
        print("You win!")
    else:
        print("You lose!")

    should_continue = input("Do you want to continue? (y/n): ").lower()
    if should_continue == "n":
        break

# The user is asked to make a choice
# If the choice is not valid
#   Print an error
# Let the computer make a choice
# Print choices (emojis - use a dictionary to map keys to a value)
# Determine the winner
# Ask the user if they want to continue
# If not
#   Terminate