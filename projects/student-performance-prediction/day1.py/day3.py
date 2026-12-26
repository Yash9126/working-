import pandas as pd

# Load dataset
data = pd.read_csv(r"C:\Users\LENOVO\Desktop\git demo\working-\projects\student-performance-prediction\dataset\student-mat.csv\student\student-mat.csv", sep=";")
# Display first 5 rows
print(data.head())

# Check dataset shape
print("Dataset Shape:", data.shape)

# Check missing values
print("\nMissing Values:")
print(data.isnull().sum())

# Check duplicate rows
print("\nDuplicate Rows:")
print(data.duplicated().sum())

# Remove duplicate rows
data = data.drop_duplicates()

# Final dataset shape
print("\nFinal Dataset Shape:", data.shape)

# Dataset information
data.info()
print(data.shape[0])
print(data.shape[1])
print(data["G3"].isnull().sum())