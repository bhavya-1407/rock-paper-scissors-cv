# ✊ Rock Paper Scissors – Computer Vision

A simple Rock Paper Scissors game that explores the intersection of **Python, Machine Learning, and Computer Vision**.

This project started as an opportunity to explore how computers can interpret human gestures through a webcam. Using hand landmark detection and a machine learning model, the game recognizes Rock, Paper, and Scissors gestures in real time and lets the user play against a computer opponent.

More than just building a game, this project has been a hands-on learning experience in data collection, feature extraction, model training, and real-time prediction.

## 🌱 About the Project

The idea behind this project was to understand how a computer can recognize hand gestures without explicitly programming rules for every possible hand position.

Instead of relying on predefined images or fixed patterns, the project uses hand landmarks extracted through MediaPipe and a Random Forest classifier trained on collected gesture data.

**Current Status:** The model is currently trained exclusively on my own hand gesture data. Consequently, it works best with my hand and may not reliably recognize gestures from other people. Expanding the dataset to include multiple participants is one of the next steps in this exploration.

## ✨ Features

- Real-time hand detection using a webcam.
- Detection of 21 hand landmarks using MediaPipe.
- Feature extraction using normalized landmark coordinates and pairwise distances.
- Machine learning-based classification of Rock, Paper, and Scissors.
- Random computer-generated moves.
- Interactive countdown before each round.
- Score tracking across multiple rounds.
- Replay and quit functionality.

## 🛠️ Tech Stack

| Technology | Usage |
|---|---|
| Python | Core programming language |
| OpenCV | Webcam access and image processing |
| MediaPipe | Hand landmark detection |
| Scikit-learn | Random Forest classification |
| NumPy | Numerical computations |
| Pandas | Dataset handling |
| Joblib | Saving and loading the trained model |

## 🧠 How It Works

The project follows a basic machine learning pipeline.

### 1. Hand Detection

MediaPipe HandLandmarker detects 21 landmarks on the user's hand through webcam input.

### 2. Feature Extraction

Raw landmark coordinates are converted into numerical features that can be used by a machine learning model.

- Extracts 21 hand landmarks.
- Normalizes coordinates relative to the wrist and hand size.
- Calculates pairwise distances between landmarks.
- Produces 210 numerical features for each sample.

### 3. Data Collection

Gesture samples are collected and stored in a CSV dataset.

The dataset contains three classes:

- ROCK
- PAPER
- SCISSORS

Different hand orientations and angles are included to explore how variations in gesture positioning affect recognition.

**Dataset limitation:** All currently collected samples belong to my own hand. The model has not yet been trained or evaluated across multiple participants.

### 4. Model Training

A Random Forest Classifier is trained using the extracted features.

- Training-test split: 80:20
- Number of estimators: 100
- Stratified train-test splitting
- Model saved using Joblib as `gesture_model.pkl`

### 5. Real-Time Prediction

The webcam continuously captures frames, detects hand landmarks, extracts features, and passes them to the trained classifier.

The predicted gesture is then displayed on the screen.

### 6. Game Logic

The computer randomly generates its move.

The user's predicted gesture and the computer's choice are compared to determine the winner. Scores are maintained across rounds until the user exits the game.

## 📊 Initial Model Results

| Parameter | Value |
|---|---|
| Classifier | Random Forest |
| Gesture Classes | 3 |
| Total Samples | 1,155 |
| Rock Samples | 365 |
| Paper Samples | 386 |
| Scissors Samples | 404 |
| Extracted Features | 210 |
| Training-Test Split | 80:20 |
| Number of Estimators | 100 |
| Test Accuracy | 96.54% |

*Note: This accuracy was obtained using a random split of data collected from my own hand. It does not represent the model's accuracy on unseen people.*

## 📁 Project Structure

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

## ⚙️ Getting Started

### Prerequisites

- Python 3.9 or compatible version supported by the installed dependencies.
- A working webcam.
- Git.

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/bhavya-1407/rock-paper-scissors-cv.git
```

**2. Navigate to the project directory**

```bash
cd rock-paper-scissors-cv
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the environment (Windows)**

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

Ensure that the required MediaPipe hand landmark model and trained classifier are available in their respective directories.

## 🎮 Controls

| Key |       Action       |
|-----|--------------------|
|  R  | Play another round |
|  Q  | Quit the game      |

### Game Sequence

1. ROCK
2. PAPER
3. SCISSORS
4. SHOOT!
5. Gesture prediction and result display.

The game keeps track of the scores across rounds until Q is pressed.

## 🚧 What's Next?

This project is still evolving. Some of the improvements I would like to explore include:

- **Multiple Participants:** Collecting gesture samples from approximately 10 additional people.
- **Better Generalization:** Training the model to recognize gestures across different hand shapes, sizes, and orientations.
- **Unseen Data Evaluation:** Testing the model on participants whose data was never included in training.
- **Prediction Stability:** Exploring ways to reduce inconsistent predictions during real-time gameplay.
- **Game Improvements:** Making the interface more interactive and polished.

## 💡 What I'm Exploring Through This Project

This project has helped me get hands-on experience with:

- Python programming and working with external libraries.
- Computer Vision and real-time webcam processing.
- Hand landmark detection using MediaPipe.
- Feature engineering and numerical data representation.
- Dataset collection, preprocessing, and train-test splitting.
- Training and evaluating a Machine Learning model.
- Integrating a trained model into a real-time application.

It is an ongoing exploration, and there's still a lot to experiment with!

---

**Built by Bhavya Reddy Gollareddy**

*An ongoing hands-on exploration of Python, Machine Learning, and Computer Vision.*
