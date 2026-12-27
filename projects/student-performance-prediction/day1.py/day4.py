import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv(
    r"C:\Users\LENOVO\Desktop\git demo\working-\projects\student-performance-prediction\dataset\student-mat.csv\student\student-mat.csv",
    sep=";"
)

# Graph 1: Final marks
data["G3"].hist()
plt.title("Student Final Marks")
plt.xlabel("Final Marks")
plt.ylabel("Number of Students")
plt.show()

# Graph 2: Average grades
data[["G1", "G2", "G3"]].mean().plot(kind="bar")
plt.title("Average Student Grades")
plt.xlabel("Exam")
plt.ylabel("Average Marks")
plt.show()

# Graph 3: Study time vs marks
data.groupby("studytime")["G3"].mean().plot(kind="bar")
plt.title("Study Time vs Final Marks")
plt.xlabel("Study Time")
plt.ylabel("Average Final Marks")
plt.show()