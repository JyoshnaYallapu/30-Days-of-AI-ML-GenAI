
# Day 9 - Decision Trees vs Random Forest

from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

# Load the Wine dataset
wine = load_wine()

X = wine.data
y = wine.target

# Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Create a Decision Tree model
decision_tree = DecisionTreeClassifier(random_state=42)

# Create a Random Forest model
random_forest = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train both models
decision_tree.fit(X_train, y_train)
random_forest.fit(X_train, y_train)

# Make predictions
dt_predictions = decision_tree.predict(X_test)
rf_predictions = random_forest.predict(X_test)

# Calculate accuracy
dt_accuracy = accuracy_score(y_test, dt_predictions)
rf_accuracy = accuracy_score(y_test, rf_predictions)

# Compare model performance
print("MODEL COMPARISON")
print("-------------------------")
print("Decision Tree Accuracy:", dt_accuracy)
print("Random Forest Accuracy:", rf_accuracy)

# Decision Tree evaluation
print("\nDECISION TREE")
print("Confusion Matrix:")
print(confusion_matrix(y_test, dt_predictions))

print("\nClassification Report:")
print(classification_report(
    y_test,
    dt_predictions,
    target_names=wine.target_names
))

# Random Forest evaluation
print("\nRANDOM FOREST")
print("Confusion Matrix:")
print(confusion_matrix(y_test, rf_predictions))

print("\nClassification Report:")
print(classification_report(
    y_test,
    rf_predictions,
    target_names=wine.target_names
))

# Display feature importance from Random Forest
print("\nTop 5 Important Features (Random Forest):")

importances = random_forest.feature_importances_

for index in importances.argsort()[::-1][:5]:
    print(wine.feature_names[index], ":", importances[index])
