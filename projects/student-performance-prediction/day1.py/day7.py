import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Load dataset
project_folder = Path(__file__).resolve().parent.parent

file_path = (
    project_folder
    / "dataset"
    / "student-mat.csv"
    / "student"
    / "student-mat.csv"
)

data = pd.read_csv(file_path, sep=";")

# Select features
features = [
    "age",
    "studytime",
    "failures",
    "absences",
    "G1",
    "G2"
]

X = data[features]
y = data["G3"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict marks
predictions = model.predict(X_test)

# Evaluate model
print("Mean Absolute Error:")
print(mean_absolute_error(y_test, predictions))

print("\nR2 Score:")
print(r2_score(y_test, predictions))

# Compare actual and predicted marks
comparison = pd.DataFrame({
    "Actual Marks": y_test.values,
    "Predicted Marks": predictions
})

print("\nActual vs Predicted:")
print(comparison.head(10))

# Create graph
plt.figure(figsize=(8, 5))

plt.scatter(y_test, predictions)

# Ideal prediction line
minimum = min(y_test.min(), predictions.min())
maximum = max(y_test.max(), predictions.max())

plt.plot(
    [minimum, maximum],
    [minimum, maximum],
    linestyle="--"
)

plt.title("Actual vs Predicted Student Marks")
plt.xlabel("Actual Marks")
plt.ylabel("Predicted Marks")

plt.grid(True)
plt.tight_layout()
plt.show()