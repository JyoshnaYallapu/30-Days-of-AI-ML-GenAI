
# Day 11 – Model Evaluation Metrics

## Topics Covered

- Model Evaluation
- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix
- True Positive (TP)
- True Negative (TN)
- False Positive (FP)
- False Negative (FN)
- Classification Report
- Comparing Machine Learning Models

## 1. What is Model Evaluation?

Model Evaluation is the process of measuring how well
a trained Machine Learning model performs on unseen data.

It helps us understand the strengths and weaknesses
of a model and compare different algorithms.

## 2. Confusion Matrix

A Confusion Matrix is a table used to compare actual
class labels with predicted class labels.

For binary classification:

- True Positive (TP): Correctly predicted positive.
- True Negative (TN): Correctly predicted negative.
- False Positive (FP): Predicted positive but actually negative.
- False Negative (FN): Predicted negative but actually positive.

## 3. Evaluation Metrics

### Accuracy

Measures the proportion of all predictions that are correct.

Accuracy = (TP + TN) / (TP + TN + FP + FN)

### Precision

Measures how many predicted positive cases are actually positive.

Precision = TP / (TP + FP)

### Recall

Measures how many actual positive cases are correctly identified.

Recall = TP / (TP + FN)

### F1-Score

The harmonic mean of Precision and Recall.

F1-Score = 2 * (Precision * Recall) / (Precision + Recall)

## 4. When to Use Each Metric?

- Accuracy: Useful when class distribution is reasonably balanced
  and the costs of different errors are similar.
- Precision: Important when false positives are costly.
- Recall: Important when false negatives are costly.
- F1-Score: Useful when both precision and recall matter.

## 5. Practical Implementation

Evaluated four classification models using the Iris dataset:

- Logistic Regression
- K-Nearest Neighbors (KNN)
- Decision Tree
- Random Forest

### Workflow

1. Load the Iris dataset.
2. Split it into training and testing sets.
3. Create four classification models.
4. Train each model.
5. Generate predictions.
6. Calculate accuracy, precision, recall and F1-score.
7. Display confusion matrices and classification reports.
8. Compare model performance using a table and bar chart.

## 6. Multi-Class Evaluation

The Iris dataset contains three flower classes.

For this implementation, weighted averaging is used
for precision, recall and F1-score.

Weighted averaging calculates each class metric
and combines them according to the number of actual
samples in that class.

## Key Takeaways

- Model evaluation helps measure prediction performance.
- Accuracy alone may not describe the complete performance.
- Precision focuses on predicted positive cases.
- Recall focuses on actual positive cases.
- F1-score balances precision and recall.
- Confusion matrices help identify different types of errors.
- Different models should be compared using the same test data.

## Tools & Libraries

- Python
- Pandas
- Matplotlib
- Scikit-learn
