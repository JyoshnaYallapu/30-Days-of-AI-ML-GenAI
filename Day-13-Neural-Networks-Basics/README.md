
# Day 13 – Neural Networks Basics

## Topics Covered

- Introduction to Neural Networks
- Artificial Neurons
- Input Layer
- Hidden Layers
- Output Layer
- Weights and Biases
- Forward Propagation
- Activation Functions
- ReLU
- Sigmoid
- Tanh
- Softmax
- Basic Neural Network Architecture

## 1. What is a Neural Network?

A Neural Network is a Machine Learning model inspired
by the way biological neurons process information.

It consists of interconnected artificial neurons
arranged in layers.

Neural Networks can learn complex patterns from data
and are widely used in image recognition, speech
recognition and natural language processing.

## 2. What is an Artificial Neuron?

An artificial neuron receives input values, multiplies
them by weights, adds a bias and applies an activation
function.

Basic calculation:

z = (w1*x1) + (w2*x2) + b

Output = Activation Function(z)

Where:

- x = Input values
- w = Weights
- b = Bias
- z = Weighted sum

## 3. Layers in a Neural Network

### Input Layer

Receives the input features from the dataset.

### Hidden Layers

Process the information and learn patterns
using weights, biases and activation functions.

A network can contain one or multiple hidden layers.

### Output Layer

Produces the final prediction.

For binary classification, the output commonly
uses a sigmoid activation.

For multi-class classification, softmax is commonly used.

## 4. Activation Functions

Activation functions introduce non-linearity into
a neural network, allowing it to learn complex patterns.

### ReLU

Rectified Linear Unit:

ReLU(x) = max(0, x)

Returns zero for negative values and the input
for positive values.

### Sigmoid

Maps values between 0 and 1.

Useful for binary classification outputs.

### Tanh

Maps values between -1 and 1.

### Softmax

Converts output scores into class probabilities
that sum to 1.

Commonly used for multi-class classification.

## 5. Forward Propagation

Forward propagation is the process of passing input
data through the network layer by layer to produce
an output prediction.

## 6. Weights and Biases

- Weights determine the strength of connections
  between neurons.
- Biases help shift a neuron's activation.

During training, the model adjusts these parameters
to reduce prediction errors.

## 7. Practical Implementation

Built a basic Neural Network classifier using
Scikit-learn's MLPClassifier.

Generated sample data using make_moons().

### Network Architecture

- Input Layer: 2 neurons
- First Hidden Layer: 8 neurons
- Second Hidden Layer: 4 neurons
- Output Layer: 1 neuron

Architecture: 2 → 8 → 4 → 1

The hidden layers use ReLU activation.
For binary classification, the output uses sigmoid.

### Workflow

1. Generate sample classification data.
2. Split the data into training and testing sets.
3. Scale the input features.
4. Create a neural network using MLPClassifier.
5. Configure hidden layers and activation function.
6. Train the network.
7. Predict the output classes.
8. Evaluate accuracy and visualize the decision boundary.

## 8. Important Scikit-learn Concepts

- MLPClassifier(): Creates a multi-layer perceptron classifier.
- hidden_layer_sizes: Defines the number of neurons in hidden layers.
- activation: Selects the hidden-layer activation function.
- max_iter: Sets the maximum number of training iterations.
- fit(): Trains the model.
- predict(): Predicts class labels.

## Key Takeaways

- Neural Networks consist of interconnected artificial neurons.
- Layers process information from input to output.
- Weights and biases are learned during training.
- Activation functions introduce non-linearity.
- Hidden layers help networks learn complex patterns.
- Network architecture affects model learning and performance.

## Tools & Libraries

- Python
- NumPy
- Matplotlib
- Scikit-learn
