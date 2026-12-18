
# Day 12 - Overfitting, Underfitting and Cross-Validation

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Generate sample classification data
X, y = make_moons(
    n_samples=500,
    noise=0.30,
    random_state=42
)

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Try Decision Trees with different depths
models = {
    "Underfitting (Depth 1)": DecisionTreeClassifier(
        max_depth=1,
        random_state=42
    ),

    "Balanced (Depth 3)": DecisionTreeClassifier(
        max_depth=3,
        random_state=42
    ),

    "Complex (No Depth Limit)": DecisionTreeClassifier(
        max_depth=None,
        random_state=42
    )
}

results = []

# Train and evaluate each model
for name, model in models.items():

    model.fit(X_train, y_train)

    # Training and testing accuracy
    train_accuracy = accuracy_score(
        y_train,
        model.predict(X_train)
    )

    test_accuracy = accuracy_score(
        y_test,
        model.predict(X_test)
    )

    # 5-fold cross-validation on training data
    cv_scores = cross_val_score(
        model,
        X_train,
        y_train,
        cv=5,
        scoring="accuracy"
    )

    results.append({
        "Model": name,
        "Training Accuracy": train_accuracy,
        "Testing Accuracy": test_accuracy,
        "CV Mean Accuracy": cv_scores.mean()
    })

# Display comparison
results_df = pd.DataFrame(results)

print("MODEL PERFORMANCE COMPARISON")
print(results_df.round(3).to_string(index=False))

# Visualize training and testing performance
results_df.set_index("Model")[
    ["Training Accuracy", "Testing Accuracy", "CV Mean Accuracy"]
].plot(
    kind="bar",
    figsize=(10, 6),
    ylim=(0, 1.05)
)

plt.title("Underfitting vs Overfitting vs Model Generalization")
plt.ylabel("Accuracy")
plt.xlabel("Decision Tree Models")
plt.xticks(rotation=15)
plt.legend(loc="lower right")
plt.tight_layout()
plt.show()
