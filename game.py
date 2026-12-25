import random
import cv2
import time

from predict import predict_gesture, close_landmarker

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

game_state = "COUNTDOWN"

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

while True:
    success, frame = camera.read()

    if not success:
        print("Webcam access denied")
        break

    frame = cv2.flip(frame, 1)

    if game_state == "COUNTDOWN":
        countdown = get_countdown(start_time)

        if countdown == "SHOOT!":
            game_state = "WAITING"

        cv2.putText(
            frame,
            countdown,
            (300, 200),
            cv2.FONT_HERSHEY_SIMPLEX,
            3,
            (0, 255, 0),
            4
        )
        
    elif game_state == "WAITING":
        player_choice = predict_gesture(frame)
        
        if player_choice is not None:
            computer_choice = random.choice(choices)
            result = find_winner(player_choice, computer_choice)
            game_state = "RESULT"
            result_start_time = time.monotonic()
        
        cv2.putText(
            frame,
            "SHOOT!",
            (300, 200),
            cv2.FONT_HERSHEY_SIMPLEX,
            3,
            (0, 255, 0),
            4
        )

    elif game_state == "RESULT":
        elapsed = time.monotonic() - result_start_time
        
        cv2.putText(
            frame,
            f"YOU: {player_choice}",
            (50, 100),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )
        
        cv2.putText(
            frame,
            f"COMPUTER: {computer_choice}",
            (50, 160),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 255, 0),
            2
        )
        
        cv2.putText(
            frame,
            result,
            (50, 230),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.2,
            (0, 255, 255),
            3
        )

        if elapsed >= 5:
            game_state = "COUNTDOWN"
            start_time = time.monotonic()
            player_choice = None
            computer_choice = None
            result = None

    cv2.imshow("Rock Paper Scissors", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
        
camera.release()
cv2.destroyAllWindows()
close_landmarker()
