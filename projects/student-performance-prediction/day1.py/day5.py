import pandas as pd

# Load dataset
# Use the SAME working CSV path from day4.py
data = pd.read_csv(
    r"C:\Users\LENOVO\Desktop\git demo\working-\projects\student-performance-prediction\dataset\student-mat.csv\student\student-mat.csv",
    sep=";"
)

# Select important features
features = [
    "age",
    "studytime",
    "failures",
    "absences",
    "G1",
    "G2"
]

# Input features
X = data[features]

# Target variable
y = data["G3"]

# Display input data
print("Input Features:")
print(X.head())

# Display target
print("\nTarget Variable:")
print(y.head())

# Check shape
print("\nX Shape:", X.shape)
print("y Shape:", y.shape)

# Check selected columns
print("\nSelected Features:")
print(X.columns)