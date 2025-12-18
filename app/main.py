from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pathlib import Path

from app.schemas import CKDInput, CKDOutput
from app.utils import predict_ckd
from datetime import datetime



app = FastAPI(
    title="CKD Prediction API",
    description="Predict Chronic Kidney Disease using Random Forest",
    version="1.0"
)

# ----------------------------
# Serve Static Files & HTML
# ----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

# Mount static folder (CSS, JS)
app.mount("/static", StaticFiles(directory=BASE_DIR / "ui" / "static"), name="static")

# Serve frontend HTML
@app.get("/", response_class=HTMLResponse)
def home():
    html_path = Path(__file__).parent.parent / "ui" / "template" / "index.html"
    if not html_path.exists():
        return HTMLResponse("<h1>index.html not found!</h1>", status_code=404)
    return html_path.read_text(encoding="utf-8")



# ----------------------------
# CKD Prediction API
# ----------------------------
@app.post("/predict", response_model=CKDOutput)
def predict(data: CKDInput):
    prediction, probability = predict_ckd(data.dict())

    # Risk classification
    if probability < 0.33:
        risk_level = "Low"
        recommendation = "Maintain healthy lifestyle and routine checkups."
        follow_up = False
    elif probability < 0.66:
        risk_level = "Moderate"
        recommendation = "Consult a nephrologist and monitor kidney function."
        follow_up = True
    else:
        risk_level = "High"
        recommendation = "Immediate medical attention recommended."
        follow_up = True

    return {
        "prediction": prediction,
        "diagnosis": "Chronic Kidney Disease" if prediction == 1 else "No CKD Detected",
        "probability": round(probability, 4),
        "risk_level": risk_level,
        "risk_score_percentage": round(probability * 100, 2),
        "recommendation": recommendation,
        "follow_up_required": follow_up,
        "model_name": "Random Forest Classifier",
        "model_version": "v1.0",
        "prediction_time": datetime.utcnow()
    }


# Optional: Simple health check
@app.get("/health")
def health_check():
    return {"status": "ok"}

