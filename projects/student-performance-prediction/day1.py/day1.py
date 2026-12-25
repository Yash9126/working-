import pandas as pd
from pathlib import Path

# Load dataset
project_folder = Path(__file__).resolve().parents[1]

file_path = (
    project_folder / "dataset" /
    "student-mat.csv" / "student" /
    "student-mat.csv"
)

data = pd.read_csv(file_path, sep=";")

# 1. Basic information
print("\nDATASET INFORMATION")
data.info()

# 2. Statistical analysis
print("\nSTATISTICAL SUMMARY")
print(data.describe())

# 3. Average marks
print("\nAVERAGE FINAL MARKS")
print(data["G3"].mean())

# 4. Highest marks
print("\nHIGHEST MARKS")
print(data["G3"].max())

# 5. Lowest marks
print("\nLOWEST MARKS")
print(data["G3"].min())

# 6. Average study time
print("\nAVERAGE STUDY TIME")
print(data["studytime"].mean())

# 7. Pass and fail students
pass_students = data[data["G3"] >= 10]
fail_students = data[data["G3"] < 10]

print("\nPASS STUDENTS:", len(pass_students))
print("FAIL STUDENTS:", len(fail_students))