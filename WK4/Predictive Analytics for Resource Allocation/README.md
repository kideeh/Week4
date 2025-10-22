Task 3: Predictive Analytics for Resource Allocation
📋 Objective

The goal of this task was to apply AI-driven predictive analytics using the Kaggle Breast Cancer dataset to build a model that predicts outcomes (malignant or benign). This simulates how AI can help allocate medical or operational resources efficiently by predicting high, medium, or low-risk cases.
Steps Performed

Data Loading and Exploration
The dataset (data.csv) was loaded using pandas and checked for missing values. The diagnosis column was converted to binary (M = 1, B = 0).

Data Preprocessing

Dropped non-relevant columns such as id.

Split features (X) and target variable (y).

Used an 80-20 train-test split.

Model Training
Trained a Random Forest Classifier (n_estimators = 100) using the training set.

Model Evaluation
Accuracy: ~0.97

F1 Score: ~0.96
These scores indicate high predictive performance and reliability.

Feature Importance Analysis
Extracted and saved feature importance data (feature_importance_results.csv) to identify the top features influencing predictions.
Deliverables

Script: task3_predictive_analytics.py

Dataset: data.csv

Output File: feature_importance_results.csv

Metrics: Accuracy & F1-score printed in terminal
Summary (≈150–200 words)

This task demonstrates how predictive analytics powered by AI can automate decision-making in data-driven environments. Using the Breast Cancer dataset, the Random Forest algorithm was trained to classify tumor cases as malignant or benign. Random Forest is particularly efficient because it combines multiple decision trees to minimize bias and overfitting. Data preprocessing ensured that irrelevant or redundant features were removed, improving model accuracy. The model achieved approximately 97% accuracy and a 0.96 F1-score, which indicates strong balance between precision and recall. Feature importance analysis revealed that measurements such as “mean concave points” and “mean radius” were the most influential in predictions. The output CSV file enables further analysis or visualization. This project highlights how AI can be used to optimize resource allocation by identifying high-priority cases early, thereby improving operational efficiency in real-world applications like healthcare or project management.