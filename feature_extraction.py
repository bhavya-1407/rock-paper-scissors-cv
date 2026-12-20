
import math
import csv

def calculate_distance(point1, point2):
    dx = point1[0] - point2[0]
    dy = point1[1] - point2[1]
    dz = point1[2] - point2[2]

    distance = math.sqrt(dx**2 + dy**2 + dz**2)

    return distance


def normalize_distance(distance, hand_size):
    normalized_distance = distance / hand_size
    return normalized_distance


def get_hand_size(landmarks):
    hand_size = calculate_distance(landmarks[0], landmarks[9])
    return hand_size


def extract_features(landmarks):
    hand_size = get_hand_size(landmarks)

    if hand_size < 1e-6:
        return None

    features = []

    for i in range(21):
        for j in range(i + 1, 21):

            distance = calculate_distance(
                landmarks[i],
                landmarks[j]
            )

            normalized = normalize_distance(
                distance,
                hand_size
            )

            features.append(normalized)

    return features


def process_dataset():

    input_file = "data/gestures.csv"
    output_file = "data/processed_gestures.csv"

    with open(input_file, "r", newline="") as file:
        reader = csv.reader(file)

        next(reader)

        with open(output_file, "w", newline="") as output:
            writer = csv.writer(output)

            header = [f"feature_{i}" for i in range(210)]
            header.append("label")

            writer.writerow(header)

            total_samples = 0
            skipped_samples = 0

            for row in reader:

                if len(row) != 64:
                    skipped_samples += 1
                    continue

                label = row[-1]

                coordinates = [
                    float(value) for value in row[:63]
                ]

                landmarks = []

                for i in range(0, 63, 3):
                    point = coordinates[i:i+3]
                    landmarks.append(point)

                features = extract_features(landmarks)

                if features is not None:
                    writer.writerow(features + [label])
                    total_samples += 1
                else:
                    skipped_samples += 1

    print("Feature extraction completed!")
    print("Total processed samples:", total_samples)
    print("Skipped samples:", skipped_samples)
    print("Saved to:", output_file)


if __name__ == "__main__":
    process_dataset()
