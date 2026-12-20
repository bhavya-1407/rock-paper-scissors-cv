import cv2
import mediapipe as mp
import joblib
import time

from feature_extraction import extract_features

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path=r"D:\Uni\adv_rock_paper_scissors\models\hand_landmarker.task"
    ),
    running_mode=VisionRunningMode.VIDEO,
    num_hands=1,
)

model = joblib.load("gesture_model.pkl")

landmarker = HandLandmarker.create_from_options(options)

camera = cv2.VideoCapture(0)

frame_number = 0

while True:
    success, frame = camera.read()

    if not success:
        print("Webcam access failed")
        break
    
    frame = cv2.flip(frame, 1)

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb_frame
    )
    
    frame_number += 1

    timestamp = int(time.monotonic() * 1000)

    results = landmarker.detect_for_video(
        mp_image,
        timestamp
    )
    
    if results.hand_landmarks:
        for hand_landmarks in results.hand_landmarks:
            landmarks = []

            for point in hand_landmarks:
                landmarks.append([point.x, point.y, point.z])

            features = extract_features(landmarks)

            if features is not None:
                prediction = model.predict([features])
                gesture = prediction[0]
            
                cv2.putText(
                    frame,
                    f"Gesture: {gesture}",
                    (20, 80),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    2
                )
            
    cv2.imshow("Rock Paper Scissors", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
landmarker.close()
cv2.destroyAllWindows()

  
    