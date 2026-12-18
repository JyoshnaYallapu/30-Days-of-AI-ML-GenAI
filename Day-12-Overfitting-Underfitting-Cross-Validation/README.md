
# Day 12 – Overfitting, Underfitting and Cross-Validation

## Topics Covered

- Model Generalization
- Underfitting
- Overfitting
- Bias and Variance
- Training Data
- Testing Data
- Train/Test Split
- Cross-Validation
- K-Fold Cross-Validation
- Model Performance Improvement

## 1. Model Generalization

Generalization is the ability of a Machine Learning model
to perform well on new, unseen data.

A good model should learn meaningful patterns rather than
simply memorizing the training dataset.

## 2. Underfitting

Underfitting occurs when a model is too simple to learn
the important patterns in the training data.

Characteristics:
- Poor training performance.
- Poor testing performance.
- High bias.

Example:
A Decision Tree with a very small maximum depth
may not capture enough patterns.

## 3. Overfitting

Overfitting occurs when a model learns the training data
too closely, including noise and unnecessary details.

Characteristics:
- Very high training performance.
- Lower testing performance.
- High variance.

Example:
An unrestricted Decision Tree may memorize
the training data.

## 4. Bias and Variance

### Bias
Error caused by overly simple assumptions in a model.

High bias can lead to underfitting.

### Variance
How much a model's predictions change when trained
on different datasets.

High variance can lead to overfitting.

## 5. Train/Test Split

Train/Test Split divides a dataset into two parts.

- Training Data: Used to train the model.
- Testing Data: Used to evaluate the model on unseen data.

Example:
- 80% Training Data
- 20% Testing Data

Scikit-learn provides train_test_split() for this purpose.

## 6. Cross-Validation

Cross-Validation is a technique used to evaluate
how consistently a model performs across different
subsets of data.

### K-Fold Cross-Validation

1. Divide the training data into K equal folds.
2. Train the model using K-1 folds.
3. Validate it using the remaining fold.
4. Repeat until every fold has been used for validation.
5. Calculate the average validation score.

In 5-fold cross-validation, the process repeats
five times.

## 7. Important Scikit-learn Functions

- train_test_split(): Splits data into training and testing sets.
- cross_val_score(): Evaluates a model using cross-validation.
- accuracy_score(): Calculates prediction accuracy.
- DecisionTreeClassifier(): Creates a Decision Tree model.

## 8. Practical Implementation

Generated a sample dataset using make_moons()
and compared Decision Trees with different depths.

### Workflow

1. Generate sample classification data.
2. Split data into training and testing sets.
3. Create Decision Trees with different maximum depths.
4. Train each model.
5. Calculate training accuracy.
6. Calculate testing accuracy.
7. Perform 5-fold cross-validation on training data.
8. Compare the results using a table and graph.

## 9. How to Improve Model Performance

- Choose suitable model complexity.
- Avoid overfitting and underfitting.
- Use cross-validation.
- Collect more representative training data.
- Tune hyperparameters.
- Evaluate using unseen testing data.

## Key Takeaways

- Underfitting means the model is too simple.
- Overfitting means the model learns training data too closely.
- Generalization measures performance on unseen data.
- Train/Test Split helps evaluate a model.
- Cross-Validation gives a more reliable view of model performance.
- Model complexity should be selected carefully.

## Tools & Libraries

- Python
- Pandas
- Matplotlib
- Scikit-learn
