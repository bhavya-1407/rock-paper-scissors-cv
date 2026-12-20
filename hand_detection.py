import cv2
import mediapipe as mp
from mediapipe.tasks.python.vision.hand_landmarker import HandLandmarksConnections

BaseOptions = mp.tasks.BaseOptions  # gives the basic settings of MediaPipe
HandLandmarker = mp.tasks.vision.HandLandmarker # tool from MediaPipe that detects hands
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions # gives us what we need to configure the hand detection

VisionRunningMode = mp.tasks.vision.RunningMode # gives different ways to process the visual data

# Configuring the hand detector:
options = HandLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path=r"D:\Uni\adv_rock_paper_scissors\models\hand_landmarker.task"  # -use this model-
    ), 
    running_mode=VisionRunningMode.VIDEO, #giving video frames
    num_hands=1,
)

def classify_gesture(hand_landmarks):
    finger_tips = [8, 12, 16, 20]
    finger_pips = [6, 10, 14, 18]
    
    extended = []
    
    for tip, pip in zip(finger_tips, finger_pips):
        extended.append(hand_landmarks[tip].y < hand_landmarks[pip].y)
        

landmarker=HandLandmarker.create_from_options(options)

camera=cv2.VideoCapture(0)

frame_number = 0

while True:
    success, frame = camera.read()
    
    if not success:
        print("Webcam access denied")
        break
    
    #mirror feed
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb_frame
    )
    
    frame_number += 1
    results = landmarker.detect_for_video(
        mp_image,
        frame_number,
    )
    
    if results.hand_landmarks:
        for hand_landmarks in results.hand_landmarks:
            # draw the connections
            for connection in HandLandmarksConnections.HAND_CONNECTIONS:
                start = hand_landmarks[connection.start]
                end = hand_landmarks[connection.end]
                
                h, w, _ = frame.shape
                
                x1, y1 = int(start.x * w), int(start.y * h)
                x2, y2 = int(end.x * w), int(end.y * h)
                
                cv2.line(frame, (x1, y1), (x2, y2), (180, 130, 255), 2)
                
            # Draw the landmark
            for landmark in hand_landmarks:
                h, w, _ = frame.shape
                x, y = int(landmark.x * w), int(landmark.y * h)
                cv2.circle(frame, (x, y), 5, (220, 160, 190), -1)
    
        cv2.putText(frame, "Hand detected", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    
    else:
        cv2.putText(frame, "No hand detected", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv2.imshow("Hand Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
landmarker.close()
cv2.destroyAllWindows()
    
    
