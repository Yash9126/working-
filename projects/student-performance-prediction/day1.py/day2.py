import pandas as pd
from pathlib import Path

# Find project folder
project_folder = Path(__file__).resolve().parents[1]

# Find actual CSV file
files = list(project_folder.rglob("student-mat.csv"))

file_path = next(
    (file for file in files if file.is_file()),
    None
)

if file_path is None:
    print("CSV file not found!")
else:
    data = pd.read_csv(file_path, sep=";")

    print("Dataset Loaded Successfully!")

    print(data.head())

    print("Average Marks:")
    print(data["G3"].mean())

    print("Highest Marks:")
    print(data["G3"].max())

    print("Lowest Marks:")
    print(data["G3"].min())

    print(data["G3"].describe())
    import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))

data["G3"].hist(bins=10)

plt.title("Student Final Marks")
plt.xlabel("Final Marks")
plt.ylabel("Number of Students")

plt.grid()
plt.tight_layout()

plt.savefig("student_marks.png")
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("student_marks.png")
plt.savefig("student_marks.png")
plt.show()