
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


round_number = 1
player_score = 0
computer_score = 0
draws = 0

while True:
    success, frame = camera.read()

    if not success:
        print("Webcam access denied")
        break

    frame = cv2.flip(frame, 1)
    original_frame = frame.copy()

    dark_overlay = frame.copy()
    dark_overlay[:] = (0, 0, 0)

    frame = cv2.addWeighted(frame, 0.80, dark_overlay, 0.20, 0)

    height, width, _ = frame.shape

    cv2.putText(
        frame,
        f"YOU: {player_score}  CPU: {computer_score}  DRAWS: {draws}",
        (20, 75),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f"ROUND {round_number}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    if game_state == "COUNTDOWN":
        countdown = get_countdown(start_time)

        if countdown == "SHOOT!":
            game_state = "WAITING"

        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 2.5
        thickness = 3

        text_size = cv2.getTextSize(
            countdown, font, font_scale, thickness
        )[0]

        text_x = (width - text_size[0]) // 2
        text_y = (height + text_size[1]) // 2

        cv2.putText(
            frame,
            countdown,
            (text_x, text_y),
            font,
            font_scale,
            (57, 255, 20),
            thickness
        )

    elif game_state == "WAITING":
        player_choice = predict_gesture(original_frame)

        cv2.putText(
            frame,
            "SHOOT!",
            (300, 200),
            cv2.FONT_HERSHEY_SIMPLEX,
            2.5,
            (57, 255, 20),
            3
        )

        if player_choice is not None:
            computer_choice = random.choice(choices)
            result = find_winner(player_choice, computer_choice)

            if result == "PLAYER WINS":
                player_score += 1
            elif result == "COMPUTER WINS":
                computer_score += 1
            else:
                draws += 1

            game_state = "RESULT"
            result_start_time = time.monotonic()

    elif game_state == "RESULT":
        elapsed = time.monotonic() - result_start_time

        cv2.putText(
            frame,
            f"YOU: {player_choice}",
            (50, 100),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"COMPUTER: {computer_choice}",
            (50, 160),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 0, 255),
            2
        )

        cv2.putText(
            frame,
            result,
            (50, 230),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.5,
            (57, 255, 20),
            3
        )

        if elapsed >= 5:
            game_state = "REMATCH"

    elif game_state == "REMATCH":
        cv2.putText(
            frame,
            "PRESS R TO PLAY AGAIN",
            (50, 300),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (57, 255, 20),
            2
        )

        cv2.putText(
            frame,
            "PRESS Q TO QUIT",
            (50, 350),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

    cv2.imshow("Rock Paper Scissors", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord("q"):
        break

    elif key == ord("r") and game_state == "REMATCH":
        round_number += 1
        game_state = "COUNTDOWN"
        start_time = time.monotonic()

camera.release()
cv2.destroyAllWindows()
close_landmarker()
