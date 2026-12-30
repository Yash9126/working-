import pandas as pd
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

# Select input features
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

# Split dataset into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create Linear Regression model
model = LinearRegression()

# Train the model
model.fit(X_train, y_train)

# Predict student marks
predictions = model.predict(X_test)

# Evaluate model
print("Actual Marks:")
print(y_test.head())

print("\nPredicted Marks:")
print(predictions[:5])

print("\nMean Absolute Error:")
print(mean_absolute_error(y_test, predictions))

print("\nR2 Score:")
print(r2_score(y_test, predictions))