AI-Powered Software Engineering Project
📌 Overview

This project demonstrates the application of AI in software engineering tasks, including code completion, automated testing, and predictive analytics. The project is divided into three main tasks:

AI-Powered Code Completion – Python function to sort dictionaries by a key.

Automated Testing with AI – Selenium WebDriver test for login pages.

Predictive Analytics for Resource Allocation – Random Forest model on the Kaggle Breast Cancer dataset.

Bonus sections include ethical reflection and an innovation proposal for AI in software engineering.
Task 1: AI-Powered Code Completion

Objective:
Sort a list of dictionaries by a specific key using both manual Python code and AI-suggested code (GitHub Copilot/Tabnine).

Implementation:

Python function sort_dicts_by_key_manual (manual)

Python function sort_dicts_by_key_ai (AI-assisted)

Analysis:

Both methods use Python’s sorted() function with a lambda key.

Efficiency: AI-suggested code may include concise syntax and inline comments, but performance is similar. Both run in O(n log n) time.
Deliverables:

task1_sort_dicts.py

README notes with 200-word comparison and sample outputs.

📝 Task 2: Automated Testing with AI

Objective:
Automate login tests for valid and invalid credentials using Selenium WebDriver.

Implementation:

Python script login_test.py

Uses explicit waits to handle element loading.

Automatically takes a screenshot (login_test_result.png) after tests.
Key Features:

Valid login test with success message verification.

Invalid login test with error message verification.

Screenshot capture for result documentation.

AI Contribution:

Automates repetitive test cases

Improves coverage and reliability compared to manual testing

Deliverables:

login_test.py

Screenshot file login_test_result.png

150-word summary describing AI benefits
Task 3: Predictive Analytics for Resource Allocation

Objective:
Train a Random Forest model on the Kaggle Breast Cancer dataset to predict outcomes (simulating resource allocation).

Implementation Steps:

Load and preprocess dataset (data.csv)

Encode target column (diagnosis)

Split data into training and testing sets

Train Random Forest classifier

Evaluate using accuracy and F1-score

Analyze and save feature importance (feature_importance_results.csv)
Performance Metrics:

Accuracy ≈ 0.97

F1 Score ≈ 0.96

Deliverables:

task3_predictive_analytics.py

data.csv

feature_importance_results.csv

⚖️ Ethical Reflection (10%)

Potential Biases:

Dataset may overrepresent certain groups (age, gender, or department) leading to biased predictions.
Mitigation:

Use fairness tools like IBM AI Fairness 360 (AIF360) for bias detection and mitigation.

Adjust training data or model outputs to ensure fair allocation decisions.

💡 Bonus Task: Innovation Challenge

Proposed AI Tool: AutoDocAI

Automatically generates and updates software documentation.

Integrates with IDEs and CI/CD pipelines.

Extracts code functionality using NLP and AST analysis, producing human-readable docs.

Benefits: saves developer time, ensures up-to-date documentation, improves onboarding, and software quality.
WK4/
├─ task1_sort_dicts.py
├─ login_test.py
├─ login_test_result.png
├─ task3_predictive_analytics.py
├─ data.csv
├─ feature_importance_results.csv
└─ README.md
