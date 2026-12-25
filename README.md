# ✊ Rock Paper Scissors – Computer Vision Game

A real-time Rock Paper Scissors game built using **Computer Vision and Machine Learning**. The project uses a webcam to detect hand gestures, classify them into Rock, Paper, or Scissors, and play against a computer opponent.

The goal is to build a gesture recognition system that works with different hand orientations and angles rather than relying on a single fixed hand position.

## 🚀 Features

- **Real-time Hand Detection:** Detects hand landmarks using MediaPipe.
- **Gesture Classification:** Uses a Machine Learning model to recognize Rock, Paper, and Scissors.
- **Angle-Based Recognition:** Trains the model with different hand orientations to improve robustness.
- **Feature Extraction:** Converts hand landmarks into numerical features for classification.
- **Interactive Gameplay:** Play against a computer that randomly selects its move.
- **Live Score Tracking:** Keeps track of user and computer scores across rounds.
- **Game Controls:** Replay rounds or quit whenever needed.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Webcam access and image processing |
| MediaPipe | Hand landmark detection |
| Scikit-learn | Gesture classification |
| NumPy | Numerical operations |
| Pandas | Dataset management |
| Joblib | Saving and loading the trained model |

## 🧠 How It Works

The project follows a machine learning pipeline:

**1. Hand Detection**

MediaPipe HandLandmarker detects 21 landmarks on the hand using webcam input.

**2. Feature Extraction**

The detected landmarks are converted into numerical features.

- 21 hand landmarks are extracted.
- Landmark coordinates are normalized relative to the wrist and hand size.
- Pairwise distances between landmarks are calculated.
- This produces 210 numerical features for each hand gesture.

**3. Dataset Collection**

Hand gesture samples are collected for three classes:

- ROCK
- PAPER
- SCISSORS

The dataset includes variations in hand orientations and angles to make the model more adaptable to different ways of showing gestures.

**4. Model Training**

A Random Forest Classifier is trained using the extracted features.

The dataset is divided into training and testing sets using an 80:20 split.

The trained model is saved as `gesture_model.pkl`.

**5. Real-Time Prediction**

The webcam captures the user's hand, extracts its features, and passes them to the trained model to predict the gesture.

**6. Gameplay**

The computer randomly selects a gesture, and the winner is determined using the standard Rock Paper Scissors rules.

## 📂 Project Structure

```text
adv_rock_paper_scissors/
│
├── data/
│   └── gestures.csv
│
├── models/
│   └── hand_landmarker.task
│
├── collect_data.py
├── feature_extraction.py
├── hand_detection.py
├── webcam_test.py
├── train_model.py
├── predict.py
├── game.py
│
├── gesture_model.pkl
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/bhavya-1407/rock-paper-scissors-cv.git
```

**2. Navigate to the project directory**

```bash
cd adv_rock_paper_scissors
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment (Windows)**

```powershell
.\venv\Scripts\Activate
```

**5. Install dependencies**

```bash
pip install opencv-python mediapipe scikit-learn numpy pandas joblib
```

**6. Run the game**

```bash
python game.py
```

Make sure your webcam is connected and the required model files are available.

## 🎮 Game Controls

| Key |           Action             |
|-----|------------------------------|
|  R  | Restart / Play another round |
|  Q  | Quit the game                |

### Gameplay Sequence

The game follows this sequence:

1. **ROCK** – Countdown begins.
2. **PAPER** – Countdown continues.
3. **SCISSORS** – Prepare your gesture.
4. **SHOOT!** – Show your hand gesture.
5. **RESULT** – The predicted gesture and winner are displayed.

The game maintains scores across multiple rounds until the user quits.

## 📊 Machine Learning Details

| Parameter | Value |
|---|---|
| Model | Random Forest Classifier |
| Classes | Rock, Paper, Scissors |
| Hand Landmarks | 21 |
| Extracted Features | 210 |
| Train-Test Split | 80:20 |
| Number of Estimators | 100 |
| Initial Model Accuracy | ~96.54% |

*The initial accuracy was obtained using the original dataset and should not be treated as the final performance on unseen users or hand orientations.*

## 🔮 Future Improvements

- Expand the dataset with samples from multiple participants.
- Improve recognition across different hand orientations, distances, and lighting conditions.
- Evaluate generalization on people whose data was not used during training.
- Improve real-time prediction stability.
- Develop a more polished game interface.

## 👩‍💻 Author

**Bhavya Reddy Gollareddy**

AI & Data Science Student 

---

*Built as a hands-on exploration of Computer Vision, feature engineering, and Machine Learning.*
