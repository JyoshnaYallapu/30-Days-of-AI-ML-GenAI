# Day 4 – Machine Learning Basics

## Topics Covered

- **Features and Labels:** Features are the input variables used for predictions; labels are the target values the model learns to predict.
- **Training and Testing Data:** Training data is used to teach the model, while testing data checks how well it performs on unseen data.
- **Scikit-learn:** A Python library that provides tools for building, training and evaluating Machine Learning models.
- **Dataset Splitting:** Divides a dataset into separate training and testing sets before model training.
- **`test_size` and `random_state`:** `test_size` controls the proportion of test data; `random_state` makes the split reproducible.

## Diagrams

### 1. Dataset Splitting
Shows how a dataset is separated into training and testing data, keeping features and labels aligned.

flowchart TD
    A[Student Dataset] --> B[Features X]
    A --> C[Label y]

    B --> D[train_test_split]
    C --> D

    D --> E[Training Data 80%]
    D --> F[Testing Data 20%]

    E --> G[X_train + y_train]
    F --> H[X_test + y_test]

### 2. Scikit-learn Overview
Shows some common Scikit-learn tasks, such as classification, regression, data splitting and model evaluation.

flowchart TD
    A[Scikit-learn] --> B[Classification]
    A --> C[Regression]
    A --> D[Model Selection]
    A --> E[Model Evaluation]
