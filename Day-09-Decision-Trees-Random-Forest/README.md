
# Day 9 – Decision Trees and Random Forest

## Topics Covered

- Introduction to Decision Trees
- Tree Structure: Root, Nodes and Leaves
- Splitting Criteria
- Gini Impurity
- Introduction to Random Forest
- Ensemble Learning
- Bagging
- Majority Voting
- Overfitting
- Model Comparison

## 1. Decision Tree

A Decision Tree is a supervised Machine Learning algorithm
used for classification and regression.

It makes predictions by splitting data into smaller groups
based on feature conditions.

### Important Terms

- Root Node: The starting point of the tree.
- Decision Node: A node where a condition is checked.
- Branch: The outcome of a decision.
- Leaf Node: The final prediction.

### Splitting Criteria

Decision Trees use criteria such as Gini Impurity and
Entropy to select splits.

Gini Impurity measures how mixed the classes are
within a group. Lower impurity indicates a purer group.

## 2. Random Forest

Random Forest is an ensemble learning algorithm that
combines multiple Decision Trees.

Each tree is trained using a sample of the training data
and a random subset of features is considered during splitting.

For classification, the final prediction is generally
determined through majority voting.

## 3. Decision Tree vs Random Forest

| Decision Tree | Random Forest |
|---|---|
| Uses one tree | Uses multiple trees |
| Easy to understand | More difficult to interpret |
| Can overfit easily | Often reduces overfitting |
| Faster to train | Usually requires more computation |
| Single model prediction | Combines tree predictions |

## 4. What is Overfitting?

Overfitting occurs when a model learns the training data
too closely, including noise and unnecessary details.

It performs well on training data but may perform poorly
on unseen data.

Random Forest often reduces overfitting by combining
predictions from multiple trees.

## 5. Practical Implementation

Compared Decision Tree and Random Forest classifiers
using the Wine dataset from Scikit-learn.

### Workflow

1. Load the Wine dataset.
2. Separate features and target labels.
3. Split data into training and testing sets.
4. Create a Decision Tree classifier.
5. Create a Random Forest classifier.
6. Train both models using the same training data.
7. Predict using the testing data.
8. Compare their performance.

## 6. Evaluation Metrics

- Accuracy
- Confusion Matrix
- Precision
- Recall
- F1-Score

## 7. Feature Importance

Random Forest provides feature importance scores
that indicate how useful each feature was for the
model's predictions.

## Key Takeaways

- Decision Trees make predictions using decision rules.
- Random Forest combines multiple Decision Trees.
- Random Forest often provides more stable predictions.
- Decision Trees are easier to interpret.
- Comparing models helps us understand their strengths
  and limitations.

## Tools & Libraries

- Python
- Scikit-learn
