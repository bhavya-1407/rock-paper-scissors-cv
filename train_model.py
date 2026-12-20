import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt
import joblib


data = pd.read_csv("data/processed_gestures.csv")

X = data.drop("label", axis=1)
y = data["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

joblib.dump(model, "gesture_model.pkl")
print("Model saved successfully!")

y_pred = model.predict(X_test)

cm = confusion_matrix(y_test, y_pred, labels=["ROCK", "PAPER", "SCISSORS"])

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["ROCK", "PAPER", "SCISSORS"]
)

display.plot()
plt.show()

accuracy = accuracy_score(y_test, y_pred)
print("Model accuracy:", accuracy * 100, "%")
print(classification_report(y_test, y_pred))







