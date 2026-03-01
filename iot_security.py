explain this code "# ============================================
# AI-Driven IoT Intrusion Detection System
# ============================================

# Import required libraries
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.metrics import accuracy_score

# -----------------------------
# Step 1: Simulate IoT Traffic Data
# -----------------------------

np.random.seed(42)

# Normal IoT traffic (label = 0)
normal_traffic = pd.DataFrame({
    "packet_rate": np.random.normal(50, 10, 500),
    "packet_size": np.random.normal(500, 50, 500),
    "connection_duration": np.random.normal(60, 10, 500),
    "label": [0] * 500
})

# Malicious IoT traffic (label = 1)
attack_traffic = pd.DataFrame({
    "packet_rate": np.random.normal(200, 50, 200),
    "packet_size": np.random.normal(1500, 300, 200),
    "connection_duration": np.random.normal(10, 5, 200),
    "label": [1] * 200
})

# Combine both datasets
data = pd.concat([normal_traffic, attack_traffic], ignore_index=True)

# -----------------------------
# Step 2: Prepare Data
# -----------------------------

X = data.drop("label", axis=1)
y = data["label"]

# Split into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# -----------------------------
# Step 3: Train Random Forest Model
# -----------------------------

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# -----------------------------
# Step 4: Evaluate Model
# -----------------------------

predictions = model.predict(X_test)

print("\n========== Model Performance ==========\n")

print("Accuracy:", accuracy_score(y_test, predictions))
print("\nClassification Report:\n")
print(classification_report(y_test, predictions))

print("Confusion Matrix:\n")
print(confusion_matrix(y_test, predictions))

# -----------------------------
# Step 5: Simulate New IoT Device Traffic
# -----------------------------

print("\n========== Real-Time Detection ==========\n")

# Change values to test normal vs attack
new_device = pd.DataFrame({
    "packet_rate": [220],          # Try 50 for normal
    "packet_size": [1600],         # Try 500 for normal
    "connection_duration": [8]     # Try 60 for normal
})

prediction = model.predict(new_device)

if prediction[0] == 1:
    print("⚠ ALERT: Suspicious IoT activity detected!")
else:
    print("✅ Traffic is normal.") "