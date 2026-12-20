
# Day 14 - Forward Propagation and Backpropagation
# Building a Neural Network from Scratch using NumPy

import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report

# 1. Generate sample data
X, y = make_moons(
    n_samples=500,
    noise=0.20,
    random_state=42
)

# 2. Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 3. Scale the features
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Convert labels into column vectors
y_train = y_train.reshape(-1, 1)
y_test = y_test.reshape(-1, 1)

# 4. Define network architecture
input_neurons = X_train.shape[1]
hidden_neurons = 8
output_neurons = 1

# 5. Initialize weights and biases
np.random.seed(42)

W1 = np.random.randn(input_neurons, hidden_neurons) * 0.1
b1 = np.zeros((1, hidden_neurons))

W2 = np.random.randn(hidden_neurons, output_neurons) * 0.1
b2 = np.zeros((1, output_neurons))

# Sigmoid activation function
def sigmoid(z):
    return 1 / (1 + np.exp(-np.clip(z, -500, 500)))

# 6. Forward propagation
def forward_propagation(X):

    # Input layer to hidden layer
    Z1 = np.dot(X, W1) + b1
    A1 = sigmoid(Z1)

    # Hidden layer to output layer
    Z2 = np.dot(A1, W2) + b2
    A2 = sigmoid(Z2)

    return Z1, A1, Z2, A2

# Binary cross-entropy loss
def calculate_loss(y_true, y_pred):

    epsilon = 1e-8

    loss = -np.mean(
        y_true * np.log(y_pred + epsilon)
        + (1 - y_true) * np.log(1 - y_pred + epsilon)
    )

    return loss

# 7. Training using forward propagation and backpropagation
learning_rate = 0.5
epochs = 5000

loss_history = []

for epoch in range(epochs):

    # Forward propagation
    Z1, A1, Z2, A2 = forward_propagation(X_train)

    # Calculate loss
    loss = calculate_loss(y_train, A2)
    loss_history.append(loss)

    # Backpropagation
    m = X_train.shape[0]

    dZ2 = A2 - y_train
    dW2 = np.dot(A1.T, dZ2) / m
    db2 = np.sum(dZ2, axis=0, keepdims=True) / m

    dA1 = np.dot(dZ2, W2.T)
    dZ1 = dA1 * A1 * (1 - A1)

    dW1 = np.dot(X_train.T, dZ1) / m
    db1 = np.sum(dZ1, axis=0, keepdims=True) / m

    # Update weights and biases
    W2 -= learning_rate * dW2
    b2 -= learning_rate * db2

    W1 -= learning_rate * dW1
    b1 -= learning_rate * db1

    if (epoch + 1) % 500 == 0:
        print(f"Epoch {epoch + 1}, Loss: {loss:.4f}")

# 8. Make predictions on test data
_, _, _, test_probabilities = forward_propagation(X_test)

y_pred = (test_probabilities >= 0.5).astype(int)

# 9. Evaluate the network
accuracy = accuracy_score(y_test, y_pred)

print("\nFinal Training Loss:", loss_history[-1])
print("Test Accuracy:", accuracy)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# 10. Plot training loss
plt.figure(figsize=(8, 5))
plt.plot(loss_history)

plt.title("Neural Network Training Loss")
plt.xlabel("Epochs")
plt.ylabel("Binary Cross-Entropy Loss")
plt.grid(True)
plt.tight_layout()
plt.show()

# 11. Visualize the decision boundary
x_min, x_max = X_train[:, 0].min() - 0.5, X_train[:, 0].max() + 0.5
y_min, y_max = X_train[:, 1].min() - 0.5, X_train[:, 1].max() + 0.5

xx, yy = np.meshgrid(
    np.linspace(x_min, x_max, 200),
    np.linspace(y_min, y_max, 200)
)

grid = np.c_[xx.ravel(), yy.ravel()]

_, _, _, grid_probabilities = forward_propagation(grid)

grid_predictions = (grid_probabilities >= 0.5).astype(int)
grid_predictions = grid_predictions.reshape(xx.shape)

plt.figure(figsize=(8, 6))

plt.contourf(
    xx,
    yy,
    grid_predictions,
    alpha=0.3,
    cmap="coolwarm"
)

plt.scatter(
    X_train[:, 0],
    X_train[:, 1],
    c=y_train.ravel(),
    cmap="coolwarm",
    edgecolors="black"
)

plt.title("Neural Network Decision Boundary")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.tight_layout()
plt.show()
