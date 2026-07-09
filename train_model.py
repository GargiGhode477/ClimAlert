import pandas as pd
import joblib
import os

from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

# -----------------------------
# Load Dataset
# -----------------------------
data = pd.read_csv("weather_dataset.csv")

# -----------------------------
# Encode Categorical Columns
# -----------------------------
condition_encoder = LabelEncoder()
data["condition"] = condition_encoder.fit_transform(data["condition"])

advice_encoder = LabelEncoder()
data["advice"] = advice_encoder.fit_transform(data["advice"])

# -----------------------------
# Features and Target
# -----------------------------
X = data[["temperature", "humidity", "condition"]]
y = data["advice"]

# -----------------------------
# Train Decision Tree
# -----------------------------
dt_model = DecisionTreeClassifier(random_state=42)
dt_model.fit(X, y)

# -----------------------------
# Train Random Forest
# -----------------------------
rf_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

rf_model.fit(X, y)

# -----------------------------
# Create models folder
# -----------------------------
if not os.path.exists("models"):
    os.makedirs("models")

# -----------------------------
# Save Models
# -----------------------------
joblib.dump(dt_model, "models/decision_tree.pkl")
joblib.dump(rf_model, "models/random_forest.pkl")
joblib.dump(condition_encoder, "models/condition_encoder.pkl")
joblib.dump(advice_encoder, "models/advice_encoder.pkl")

print("=" * 50)
print("✅ Decision Tree Model Saved")
print("✅ Random Forest Model Saved")
print("✅ Encoders Saved")
print("🎉 Training Completed Successfully!")
print("=" * 50)