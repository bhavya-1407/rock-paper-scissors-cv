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

def predict_gesture(frame):
    features = None
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    timestamp = int(time.monotonic() * 1000)
    
    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb_frame
    )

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
        return gesture
    
    return None


def close_landmarker():
    landmarker.close()
    