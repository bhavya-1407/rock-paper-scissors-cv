import random
import cv2
import time

def get_countdown(start_time):
    elapsed = time.monotonic() - start_time

    if elapsed < 1:
        return "ROCK"
    elif elapsed < 2:
        return "PAPER"
    elif elapsed < 3:
        return "SCISSORS"
    else:
        return "SHOOT!"

camera = cv2.VideoCapture(0)

start_time = time.monotonic()

while True:
    success, frame = camera.read()
    
    if not success:
        print("Webcam access denied")
        break
    
    frame = cv2.flip(frame, 1)
    
    countdown = get_countdown(start_time)
    
    cv2.putText(
        frame,
        countdown,
        (300, 200),
        cv2.FONT_HERSHEY_SIMPLEX,
        3,
        (0, 255, 0),
        4
    )
    
    cv2.imshow("Rock Paper Scissors", frame)
    
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
        
camera.release()
cv2.destroyAllWindows()

choices = ["ROCK", "PAPER", "SCISSORS"]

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