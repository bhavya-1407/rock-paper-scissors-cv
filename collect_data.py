
import cv2
import mediapipe as mp
import csv
import os
import time

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

MODEL_PATH = r"models\hand_landmarker.task"

options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=MODEL_PATH),
    running_mode=VisionRunningMode.VIDEO,
    num_hands=1
)

landmarker = HandLandmarker.create_from_options(options)

camera = cv2.VideoCapture(0)

os.makedirs("data", exist_ok=True)

file_path = os.path.join("data", "gestures.csv")

file_exists = os.path.exists(file_path)

file = open(file_path, "a", newline="")
writer = csv.writer(file)

if not file_exists or os.path.getsize(file_path) == 0:
    writer.writerow(
        [f"{axis}{i}" for i in range(21)
        for axis in ("x", "y", "z")] + ["label"]
    )

label = None

sample_count = {
    "ROCK": 0,
    "PAPER": 0,
    "SCISSORS": 0
}

last_saved = 0
sample_interval = 0.1
frame_number = 0

while camera.isOpened():

    success, frame = camera.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb_frame
    )

    timestamp = int(time.monotonic() * 1000)

    result = landmarker.detect_for_video(mp_image, timestamp)

    # Display recording status
    status = label if label is not None else "PAUSED"

    cv2.putText(
        frame,
        f"Recording: {status}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0) if label else (0, 0, 255),
        2
    )

    for i, (gesture, count) in enumerate(sample_count.items()):
        cv2.putText(
            frame,
            f"{gesture}: {count}",
            (20, 80 + i * 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

    # Display webcam
    cv2.imshow("Gesture Data Collection", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord("q"):
        break

    elif key == ord("r"):
        label = "ROCK"
        last_saved = 0

    elif key == ord("p"):
        label = "PAPER"
        last_saved = 0

    elif key == ord("s"):
        label = "SCISSORS"
        last_saved = 0

    elif key == ord("x"):
        label = None

    # Automatically collect landmarks
    current_time = time.monotonic()

    if result.hand_landmarks and label is not None:

        if current_time - last_saved >= sample_interval:

            hand = result.hand_landmarks[0]

            coordinates = []

            for point in hand:
                coordinates.extend([
                    point.x,
                    point.y,
                    point.z
                ])

            writer.writerow(coordinates + [label])
            file.flush()

            sample_count[label] += 1
            last_saved = current_time

            print(f"Saved: {label} - {sample_count[label]}")

camera.release()
cv2.destroyAllWindows()
file.close()
landmarker.close()
