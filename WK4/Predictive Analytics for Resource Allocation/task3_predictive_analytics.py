# Task 3: Predictive Analytics for Resource Allocation
# Author: fancy
# Description: Train a Random Forest model on the Kaggle Breast Cancer dataset
# to predict issue priority (high/medium/low) — simulated for demonstration.

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score
import os

# --- Step 1: Confirm file and working directory ---
print("📁 Current working directory:", os.getcwd())

# --- Step 2: Load dataset ---
data = pd.read_csv("data.csv")
print("✅ Data loaded successfully!")
print("Shape of dataset:", data.shape)
print(data.head(), "\n")

# --- Step 3: Basic preprocessing ---
# Drop ID column if it exists
if 'id' in data.columns:
    data = data.drop(columns=['id'])

# Convert diagnosis column to binary (M = 1, B = 0)
if 'diagnosis' in data.columns:
    data['diagnosis'] = data['diagnosis'].map({'M': 1, 'B': 0})

# Split features and target
X = data.drop(columns=['diagnosis'])
y = data['diagnosis']

# --- Step 4: Train/test split ---
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# --- Step 5: Train model ---
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# --- Step 6: Predict and evaluate ---
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print(f"🎯 Model Accuracy: {accuracy:.2f}")
print(f"🎯 Model F1 Score: {f1:.2f}")

# --- Step 7: Save feature importance (optional visualization step) ---
importance = pd.DataFrame({
    'Feature': X.columns,
    'Importance': model.feature_importances_
}).sort_values(by='Importance', ascending=False)

print("\n🔍 Top 5 Important Features:")
print(importance.head())

# --- Step 8: Save results to CSV (for documentation) ---
importance.to_csv("feature_importance_results.csv", index=False)
print("\n📄 Feature importance results saved to 'feature_importance_results.csv'")
