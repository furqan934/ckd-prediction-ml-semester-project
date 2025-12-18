import joblib
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "model" / "ckd_random_forest_model.pkl"
SCALER_PATH = BASE_DIR / "model" / "scaler.pkl"
FEATURES_PATH = BASE_DIR / "model" / "feature_names.pkl"

# Load artifacts once
model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)
feature_names = joblib.load(FEATURES_PATH)

def preprocess_input(input_data: dict):
    """
    Convert user input dictionary into scaled dataframe
    """
    df = pd.DataFrame([input_data])

    # Ensure correct feature order
    df = df[feature_names]

    # Scale
    df_scaled = scaler.transform(df)
    return df_scaled

def predict_ckd(input_data: dict):
    X_scaled = preprocess_input(input_data)
    prediction = model.predict(X_scaled)[0]
    probability = model.predict_proba(X_scaled)[0][1]

    return prediction, probability
