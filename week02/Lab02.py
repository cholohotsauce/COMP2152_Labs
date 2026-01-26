# Lab 2 - Week 02
# Arcadio Vega

import random

choices = ["Rock", "Paper", "Scissors"]

playerChoice = input(
    "Choose a number between the following list: 1-Rock, 2-Paper, 3-Scissors: "
)

playerChoice = int(playerChoice)

# User Input check
if playerChoice < 1 or playerChoice > 3:
    print("Error: You should choose a number between 1 and 3!")
else:
    computerChoice = random.randint(1, 3)

    print("You chose:", choices[playerChoice - 1])
    print("Computer chose:", choices[computerChoice - 1])

    # Game logic
    if playerChoice == computerChoice:
        print("Result: It's a tie!")
    elif (
        (playerChoice == 1 and computerChoice == 3)
        or (playerChoice == 2 and computerChoice == 1)
        or (playerChoice == 3 and computerChoice == 2)
    ):
        print("Result: You win!")
    else:
        print("Result: Computer wins!")