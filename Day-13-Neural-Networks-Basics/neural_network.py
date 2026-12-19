
# Day 13 - Neural Networks Basics

import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score, classification_report

# Generate sample classification data
X, y = make_moons(
    n_samples=500,
    noise=0.20,
    random_state=42
)

# Split into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Create a neural network
model = make_pipeline(
    StandardScaler(),
    MLPClassifier(
        hidden_layer_sizes=(8, 4),
        activation="relu",
        solver="adam",
        max_iter=2000,
        random_state=42
    )
)

# Train the neural network
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)

print("Neural Network Accuracy:", accuracy)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Display the network architecture
neural_network = model.named_steps["mlp"]

print("\nNetwork Architecture:")
print("Input features:", X.shape[1])
print("Hidden layers:", neural_network.hidden_layer_sizes)
print("Output classes:", neural_network.n_outputs_)

print("\nNumber of neurons in each layer:")
print(
    [X.shape[1]]
    + list(neural_network.hidden_layer_sizes)
    + [neural_network.n_outputs_]
)

print("\nWeight matrix shapes:")
for index, weights in enumerate(neural_network.coefs_):
    print(f"Layer {index + 1}: {weights.shape}")

# Visualize the decision boundary
x_min, x_max = X[:, 0].min() - 0.5, X[:, 0].max() + 0.5
y_min, y_max = X[:, 1].min() - 0.5, X[:, 1].max() + 0.5

xx, yy = np.meshgrid(
    np.linspace(x_min, x_max, 300),
    np.linspace(y_min, y_max, 300)
)

grid = np.c_[xx.ravel(), yy.ravel()]
predictions = model.predict(grid)
predictions = predictions.reshape(xx.shape)

plt.figure(figsize=(8, 6))

plt.contourf(
    xx,
    yy,
    predictions,
    alpha=0.3,
    cmap="coolwarm"
)

plt.scatter(
    X[:, 0],
    X[:, 1],
    c=y,
    cmap="coolwarm",
    edgecolors="black",
    s=30
)

plt.title("Neural Network - Decision Boundary")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.show()
