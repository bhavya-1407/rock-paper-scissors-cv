import random

choices = ["ROCK", "PAPER", "SCISSORS"]

computer_choice = random.choice(choices)

print("Computer chose:", computer_choice)

def find_winner(player, computer):
    if player == computer:
        return "DRAW"

    elif player == "ROCK" and computer == "SCISSORS":
        return "PLAYER WINS"

    elif player == "PAPER" and computer == "ROCK":
        return "PLAYER WINS"

    elif player == "SCISSORS" and computer == "PAPER":
        return "PLAYER WINS"

    else:
        return "COMPUTER WINS"
    
player_choice = "PAPER"

result = find_winner(player_choice, computer_choice)

print("Player chose:", player_choice)
print(result)

import time
cv2.putText(
    frame,
    "3",
    (300, 200),
    cv2.FONT_HERSHEY_SIMPLEX,
    3,
    (0, 255, 0),
    4
)
