import pandas as pd
from sklearn.model_selection import train_test_split

# Load the dataset
df = pd.read_csv("student_dataset.csv")

print("Original Dataset:")
print(df)

# Separate features and labels
X = df[["study_hours", "attendance", "previous_marks"]]
y = df["result"]

print("\nFeatures:")
print(X)

print("\nLabels:")
print(y)

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Display the split results
print("\nTraining Features:")
print(X_train)

print("\nTesting Features:")
print(X_test)

print("\nTraining Labels:")
print(y_train)

print("\nTesting Labels:")
print(y_test)

# Check dataset sizes
print("\nDataset Sizes:")
print("Total records:", len(df))
print("Training records:", len(X_train))
print("Testing records:", len(X_test))
