
# Day 8 – K-Nearest Neighbors (KNN)

## Topics Covered

- Introduction to K-Nearest Neighbors
- Supervised Machine Learning
- Instance-Based Learning
- Distance Measurement
- Euclidean Distance
- Choosing the Value of K
- Feature Scaling
- Classification using KNN
- Model Evaluation

## What is K-Nearest Neighbors?

K-Nearest Neighbors (KNN) is a supervised Machine Learning algorithm
used for classification and regression.

It predicts the output of a new data point by identifying the
K closest data points in the training dataset.

For classification, the predicted class is selected using
majority voting among the nearest neighbors.

## How KNN Works

1. Choose the value of K.
2. Calculate the distance between the new data point and training points.
3. Identify the K nearest neighbors.
4. Count the class labels of those neighbors.
5. Assign the majority class to the new data point.

## Distance Measurement

KNN commonly uses Euclidean Distance to measure the distance
between two data points.

## Why Feature Scaling?

KNN uses distance calculations. Features with larger numerical
ranges can dominate these calculations.

StandardScaler brings features to comparable scales.

## Practical Implementation

Implemented a KNN classification model using:

- Iris dataset from Scikit-learn
- train_test_split()
- StandardScaler()
- KNeighborsClassifier()
- Accuracy Score
- Confusion Matrix
- Classification Report

The model predicts the species of Iris flowers using
their sepal and petal measurements.

## Important Parameters

- n_neighbors = 5: Considers the five nearest neighbors.
- test_size = 0.2: Uses 20% of the data for testing.
- random_state = 42: Makes the split reproducible.
- stratify = y: Preserves class proportions in the split.

## Evaluation Metrics

- Accuracy
- Confusion Matrix
- Precision
- Recall
- F1-Score

## Key Takeaways

- KNN is a supervised learning algorithm.
- It can be used for classification and regression.
- It predicts classes using the nearest neighbors.
- Feature scaling is important because KNN relies on distance.
- The choice of K affects model performance.

## Tools & Libraries

- Python
- NumPy
- Scikit-learn
