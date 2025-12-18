from pydantic import BaseModel
from typing import List
from datetime import datetime

class CKDInput(BaseModel):
    age: float
    gender: int
    blood_pressure: float
    specific_gravity: float
    albumin: float
    sugar: float
    pus_cell: int
    pus_cell_clumps: int
    bacteria: int
    blood_glucose_random: float
    blood_urea: float
    serum_creatinine: float
    sodium: float
    potassium: float
    hemoglobin: float
    packed_cell_volume: float
    white_blood_cell_count: float
    red_blood_cell_count: float
    hypertension: int
    diabetes_mellitus: int
    coronary_artery_disease: int
    appetite: int
    anemia: int
    pedal_edema: int

class CKDOutput(BaseModel):
    # Core Prediction
    prediction: int                     # 0 = No CKD, 1 = CKD
    diagnosis: str                      # "Chronic Kidney Disease" / "No CKD Detected"
    probability: float                  # 0.0 – 1.0

    # Risk Stratification
    risk_level: str                     # Low / Moderate / High
    risk_score_percentage: float        # 0 – 100 %

    # Clinical Guidance
    recommendation: str                 # Doctor-style recommendation
    follow_up_required: bool            # True / False

    # Model Transparency (Very Important for FYP)
    model_name: str                     # "Random Forest Classifier"
    model_version: str                  # "v1.0"
    
    # System Metadata
    prediction_time: datetime
