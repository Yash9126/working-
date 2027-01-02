from pathlib import Path
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

file_path = BASE_DIR / "dataset" / "student-mat.csv" / "student" / "student-mat.csv"

data = pd.read_csv(file_path, sep=";")

print(data.head())

# Select input features
X = data[[
    "age",
    "studytime",
    "failures",
    "absences",
    "G1",
    "G2"
]]

# Select target
y = data["G3"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# New student information
new_student = pd.DataFrame({
    "age": [17],
    "studytime": [2],
    "failures": [0],
    "absences": [3],
    "G1": [12],
    "G2": [15]
})

# Predict final marks
prediction = model.predict(new_student)

# Display result
print("\nStudent Information:")
print(new_student)

print("\nPredicted Final Marks:")
print(round(prediction[0], 2))