# ============================================================
# PROJECT: Chronic Kidney Disease Prediction (Random Forest)
# FILE: model.py
# PURPOSE: Preprocess data, train a high-accuracy CKD prediction model,
#          evaluate it, visualize results, and save model artifacts.
# ============================================================

# -----------------------------
# PART 0: IMPORT LIBRARIES
# -----------------------------
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, roc_auc_score
from sklearn.ensemble import RandomForestClassifier
from imblearn.over_sampling import SMOTE

import joblib
import warnings
warnings.filterwarnings("ignore")


# -----------------------------
# PART 1: LOAD DATA
# -----------------------------
print("📌 Project: Chronic Kidney Disease Prediction (Random Forest)")
print("🎯 Goal: Predict CKD using a Random Forest Classifier")

# Robust path handling
BASE_DIR = Path(__file__).resolve().parent.parent  # go up one level to project root
DATA_PATH = BASE_DIR / "data" / "raw" / "ckd_dataset.csv"

# Load dataset
df = pd.read_csv(DATA_PATH)
print("✅ Dataset loaded successfully")
print(df.head())

# -----------------------------
# PART 2: DATA CLEANING & PREPROCESSING
# -----------------------------
# Replace common missing value placeholders with NaN
df = df.replace("?", np.nan)

# Strip whitespaces from string columns
df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)

# Map common categorical values to numeric
mapping = {
    "yes": 1, "no": 0,
    "present": 1, "notpresent": 0,
    "normal": 1, "abnormal": 0,
    "good": 1, "poor": 0,
    "absent": 0
}
df = df.replace(mapping)

# Convert all numeric-like columns
for col in df.columns:
    try:
        df[col] = pd.to_numeric(df[col])
    except:
        pass

# Separate numeric and categorical columns
num_cols = df.select_dtypes(include=["float64", "int64"]).columns
cat_cols = df.select_dtypes(include=["object"]).columns

# Impute missing numeric values with median
if len(num_cols) > 0:
    df[num_cols] = SimpleImputer(strategy="median").fit_transform(df[num_cols])

# Impute missing categorical values with most frequent
if len(cat_cols) > 0:
    df[cat_cols] = SimpleImputer(strategy="most_frequent").fit_transform(df[cat_cols])
    # Encode categorical features
    for col in cat_cols:
        df[col] = LabelEncoder().fit_transform(df[col])

print("✅ Data cleaning and preprocessing completed")
print("Missing values after cleaning:")
print(df.isnull().sum())


# -----------------------------
# PART 3: EXPLORATORY DATA ANALYSIS (EDA)
# -----------------------------
target_col = "ckd"

# Class distribution plot
plt.figure(figsize=(5, 4))
sns.countplot(x=target_col, data=df)
plt.title("CKD vs Non-CKD Distribution")
plt.xlabel("0 = Non-CKD | 1 = CKD")
plt.ylabel("Count")
plt.show()

# Correlation heatmap
plt.figure(figsize=(14, 10))
sns.heatmap(df.corr(), cmap="coolwarm", annot=False)
plt.title("Feature Correlation Heatmap")
plt.show()


# -----------------------------
# PART 4: FEATURE ENGINEERING + SPLIT + SCALING
# -----------------------------
X = df.drop(columns=[target_col])
y = df[target_col]

# Handle class imbalance using SMOTE
smote = SMOTE(random_state=42)
X_res, y_res = smote.fit_resample(X, y)

print("After SMOTE class distribution:")
print(pd.Series(y_res).value_counts())

# Train-test split (70% train, 30% test)
X_train, X_test, y_train, y_test = train_test_split(
    X_res, y_res,
    test_size=0.2,
    random_state=42,
    stratify=y_res
)

# Feature scaling makes all features comparable by putting them on the same scale.
# We only fit on training data to avoid data leakage.
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print(" Feature scaling completed")


# PART 5: RANDOM FOREST MODEL TRAINING
# -----------------------------
rf_model = RandomForestClassifier(
    n_estimators=300,
    random_state=42,
    class_weight="balanced",
    n_jobs=-1
)

print("🚀 Training Random Forest model...")
rf_model.fit(X_train_scaled, y_train)

# Predictions
y_pred = rf_model.predict(X_test_scaled)
y_proba = rf_model.predict_proba(X_test_scaled)[:, 1]

# Metrics
# “Our model correctly predicts CKD status in about 98 out of 100 cases.”
accuracy = accuracy_score(y_test, y_pred) * 100
# distinguishes between CKD and Non-CKD
roc_auc = roc_auc_score(y_test, y_proba) * 100

print(f"\n✅ Accuracy: {accuracy:.2f}%")
print(f"✅ ROC-AUC: {roc_auc:.2f}%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred))



# PART 6: CONFUSION MATRIX
# -----------------------------
cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(5, 4))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues")
plt.title("Confusion Matrix - Random Forest")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()


# PART 7: FEATURE IMPORTANCE
feature_importance = pd.Series(
    rf_model.feature_importances_,
    index=X.columns
).sort_values(ascending=False)

plt.figure(figsize=(10, 6))
feature_importance.head(15).plot(kind="bar")
plt.title("Top 15 Important Features for CKD Prediction")
plt.ylabel("Importance Score")
plt.show()

print("\n🔍 Top 10 Features:")
print(feature_importance.head(10))


# PART 8: SAVE MODEL & SCALER
# -----
MODEL_PATH = BASE_DIR / "model" / "ckd_random_forest_model.pkl"
SCALER_PATH = BASE_DIR / "model" / "scaler.pkl"

# Ensure model directory exists
MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)

# Save model and scaler
joblib.dump(rf_model, MODEL_PATH)
joblib.dump(scaler, SCALER_PATH)

print("\n💾 Model and scaler saved successfully!")
print(f"Model saved at: {MODEL_PATH}")
print(f"Scaler saved at: {SCALER_PATH}")


# Save feature names (important for prediction)
FEATURES_PATH = BASE_DIR / "model" / "feature_names.pkl"
joblib.dump(list(X.columns), FEATURES_PATH)

print(f"Feature names saved at: {FEATURES_PATH}")

