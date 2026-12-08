
import pandas as pd

# 1. Creating a DataFrame
data = {
    "Name": ["Jyothi", "Arjun", "Sneha", "Ravi"],
    "Marks": [88, 76, 92, 65],
    "Department": ["CSE", "ECE", "CSE", "IT"],
    "Attendance": [90, 80, 96, 70]
}

df = pd.DataFrame(data)

print("Student Dataset:")
print(df)

# 2. Inspecting the Dataset
print("\nFirst 5 rows:")
print(df.head())

print("\nLast 5 rows:")
print(df.tail())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

# 3. Selecting Columns
print("\nStudent Names:")
print(df["Name"])

print("\nNames and Marks:")
print(df[["Name", "Marks"]])

# 4. Filtering Rows
print("\nStudents scoring above 80:")
print(df[df["Marks"] > 80])

print("\nCSE Students:")
print(df[df["Department"] == "CSE"])

# 5. Multiple Conditions
print("\nCSE Students scoring above 80:")
print(df[(df["Department"] == "CSE") & (df["Marks"] > 80)])

print("\nStudents with attendance below 75:")
print(df[df["Attendance"] < 75])

# 6. Reading a CSV file

df = pd.read_csv("student_dataset.csv")

print("\nReading data from CSV:")
print(df)

# Filtering data from CSV
print("\nStudents scoring above 80:")
print(df[df["Marks"] > 80])
