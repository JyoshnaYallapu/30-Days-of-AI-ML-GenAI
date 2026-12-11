import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

# Load dataset
df = pd.read_csv("student_marks.csv")

# Separate features and target
X = df[["study_hours"]]
y = df["marks"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create Linear Regression model
model = LinearRegression()

# Train the model
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate model
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)

print("Actual Marks:")
print(list(y_test))

print("\nPredicted Marks:")
print(y_pred)

print("\nMean Absolute Error:", mae)
print("Mean Squared Error:", mse)

# Predict marks for a new student
new_student = pd.DataFrame({"study_hours": [7.5]})
prediction = model.predict(new_student)

print("\nPredicted marks for 7.5 study hours:", prediction[0])
