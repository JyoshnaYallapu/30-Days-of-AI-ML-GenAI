
# Day 14 – Forward Propagation and Backpropagation

## Topics Covered

- Neural Network Training
- Forward Propagation
- Backpropagation
- Weights and Biases
- Sigmoid Activation Function
- Binary Cross-Entropy Loss
- Gradient Descent
- Learning Rate
- Epochs
- Weight Updates

## 1. Forward Propagation

Forward Propagation is the process of passing input
data through the neural network to generate predictions.

The data moves from the input layer through the hidden
layer and finally reaches the output layer.

### Steps

1. Receive input features.
2. Multiply inputs by weights.
3. Add biases.
4. Apply an activation function.
5. Pass the result to the next layer.
6. Generate the final prediction.

### Mathematical Representation

Hidden Layer:

Z1 = XW1 + b1

A1 = Sigmoid(Z1)

Output Layer:

Z2 = A1W2 + b2

A2 = Sigmoid(Z2)

Where:
- X = Input data
- W = Weights
- b = Biases
- Z = Weighted sum
- A = Activated output

## 2. Loss Function

A loss function measures the difference between
the actual output and the predicted output.

Binary Cross-Entropy is commonly used for binary
classification problems.

The goal is to minimize the loss during training.

## 3. Backpropagation

Backpropagation is the process of calculating gradients
of the loss with respect to the network's weights
and biases.

It uses the chain rule of calculus to determine
how each parameter contributed to the prediction error.

### Steps

1. Calculate the prediction error.
2. Calculate gradients at the output layer.
3. Propagate the gradients backward through hidden layers.
4. Calculate gradients for weights and biases.
5. Update the parameters using gradient descent.

## 4. Gradient Descent

Gradient Descent is an optimization algorithm used
to update weights and biases to reduce the loss.

Weight Update:

W = W - Learning Rate * Gradient

Bias Update:

b = b - Learning Rate * Gradient

## 5. Important Terms

### Learning Rate
Controls how large each parameter update is.

### Epoch
One complete pass through the training dataset.

### Gradient
Indicates how the loss changes with respect
to a weight or bias.

### Weight
Controls the strength of a connection between neurons.

### Bias
An additional learnable parameter that shifts
the neuron's weighted sum.

## 6. Practical Implementation

Built a simple binary classification neural network
from scratch using NumPy.

### Network Architecture

- Input Layer: 2 neurons
- Hidden Layer: 8 neurons
- Output Layer: 1 neuron

Architecture: 2 → 8 → 1

Sigmoid activation is used in both the hidden
and output layers.

### Workflow

1. Generate sample data using make_moons().
2. Split data into training and testing sets.
3. Scale the input features.
4. Initialize weights and biases.
5. Perform forward propagation.
6. Calculate binary cross-entropy loss.
7. Perform backpropagation.
8. Update weights and biases using gradient descent.
9. Repeat the training process for multiple epochs.
10. Evaluate predictions on test data.

## 7. Visualizations

- Training Loss Curve
- Neural Network Decision Boundary

The loss curve helps observe how the model's
training loss changes over epochs.

The decision boundary shows how the trained network
separates the two classes.

## Key Takeaways

- Forward propagation generates predictions.
- Loss measures prediction error.
- Backpropagation calculates gradients.
- Gradient descent updates weights and biases.
- Learning rate controls the size of parameter updates.
- Repeated training helps the network learn patterns.

## Tools & Libraries

- Python
- NumPy
- Matplotlib
- Scikit-learn
