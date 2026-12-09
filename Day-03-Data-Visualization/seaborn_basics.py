
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Creating a student dataset
data = {
    "Student": ["A", "B", "C", "D", "E", "F", "G", "H"],
    "Marks": [85, 90, 78, 95, 60, 75, 88, 70]
}

# Converting dictionary into a DataFrame
df = pd.DataFrame(data)

print("Student Dataset:")
print(df)


# 1. Histogram using Seaborn
plt.figure(figsize=(8, 5))

sns.histplot(data=df, x="Marks", bins=5)

plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Number of Students")

plt.show()


# 2. Box Plot using Seaborn
plt.figure(figsize=(8, 5))

sns.boxplot(data=df, x="Marks")

plt.title("Spread of Student Marks")
plt.xlabel("Marks")

plt.show()


# 3. Bar Plot using Seaborn
plt.figure(figsize=(8, 5))

sns.barplot(data=df, x="Student", y="Marks")

plt.title("Student-wise Marks")
plt.xlabel("Students")
plt.ylabel("Marks")

plt.show()

