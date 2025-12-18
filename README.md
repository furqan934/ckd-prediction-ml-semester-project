# ckd-prediction-ml-semester-project
=======
# 🩺 CKD Prediction System

A full-stack **Machine Learning web application** that predicts **Chronic Kidney Disease (CKD)** using patient clinical data.  
The system uses a **Random Forest classifier** for high accuracy and provides an **interactive dashboard** for real-time predictions and visual insights.

---

## 📌 Project Overview

Chronic Kidney Disease (CKD) is a serious medical condition that often goes undetected until advanced stages.  
This project aims to assist early diagnosis by leveraging **Machine Learning** and **clinical data analysis**.

The application allows users to:
- Enter patient health parameters
- Predict CKD risk in real-time
- View probability scores and risk levels
- Understand important medical features contributing to CKD

---

## 🚀 Features

- ✅ CKD prediction using **Random Forest**
- 📊 Probability visualization (CKD vs Safe)
- 📈 Feature importance chart
- 🎯 Risk percentage & confidence score
- 🖥️ Interactive and animated dashboard UI
- ⚡ FastAPI backend for fast inference
- 🌐 Frontend built with HTML, CSS, JavaScript & Chart.js

---

## 🖼️ Project Screenshot

**CKD Prediction Dashboard UI**  

![CKD Prediction Dashboard](./screenshots/ckd_dashboard.png)

> Place your screenshot in `screenshots/ckd_dashboard.png`.  
> It shows the **input form, risk bars, probability chart, and feature importance chart**.

---

## 🧠 Machine Learning Model

- **Algorithm:** Random Forest Classifier  
- **Type:** Binary Classification (CKD / No CKD)  
- **Training/Test Split:** 70% Training, 30% Testing  
- **Performance Metrics:**
  - Accuracy: ~97%
  - ROC-AUC: ~98%
  - Precision, Recall, F1-score evaluated
- **Output:**
  - Prediction (CKD / No CKD)
  - Probability score
  - Risk percentage
  - Medical recommendation

---

## 📂 Project Structure
```bash
ckd-prediction-system/
│
├── app/
│ ├── main.py # FastAPI entry point
│ ├── schemas.py # Pydantic data models
│ ├── utils.py # Prediction logic
│
├── model/
│ ├── scaler.pkl # Trained ML model
| ├── ckd_best_model.pkl # Trained ML model
| ├── feature_names.pkl # Trained ML model
| ├── ckd_random_forest_model.pkl # Trained ML model
│
├── static/
│ ├── style.css # Dashboard styling
│ ├── app.js # Frontend logic
│
├── templates/
│ ├── index.html # Dashboard UI
│
├── screenshots/
│ └── ckd_dashboard.png # UI screenshot
│
├── requirements.txt # Python dependencies
├── README.md # Project documentation

```

---

## 🖥️ Tech Stack

### Backend
- Python
- FastAPI
- Scikit-learn
- Pandas
- NumPy
- Uvicorn

### Frontend
- HTML5
- CSS3 (Animations & UI)
- JavaScript
- Chart.js

---

## 📊 Input Features

The model uses the following patient parameters:

- Age
- Gender
- Blood Pressure
- Specific Gravity
- Albumin
- Sugar
- Blood Glucose Random
- Blood Urea
- Serum Creatinine
- Sodium
- Potassium
- Hemoglobin
- Packed Cell Volume
- White Blood Cell Count
- Red Blood Cell Count
- Hypertension
- Diabetes Mellitus
- Coronary Artery Disease
- Appetite
- Anemia
- Pedal Edema
- Pus Cell
- Pus Cell Clumps
- Bacteria

---

## 📈 Output Explanation

- **Prediction:** CKD Detected / No CKD Detected
- **Probability:** Likelihood of CKD
- **Risk Percentage:** Visual risk level
- **Confidence Score:** Model certainty
- **Recommendation:** Health advice based on risk

---

## ⚙️ Installation & Setup

Follow these steps to run the project locally:

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/ckd-prediction-system.git
cd ckd-prediction-system
2️⃣ Create Virtual Environment
bash
Copy code
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
3️⃣ Install Dependencies
bash
Copy code
pip install -r requirements.txt
4️⃣ Run FastAPI Server
bash
Copy code
uvicorn app.main:app --reload
5️⃣ Open Dashboard
Open templates/index.html in your browser
or visit:

cpp
Copy code
http://127.0.0.1:8000
🧪 API Endpoint
POST /predict
Request Body (JSON):

json
Copy code
{
  "age": 60,
  "gender": 1,
  "blood_pressure": 160,
  "specific_gravity": 1.025,
  "albumin": 3,
  "sugar": 1,
  "blood_glucose_random": 180,
  "blood_urea": 60,
  "serum_creatinine": 3.0,
  "sodium": 130,
  "potassium": 5.5,
  "hemoglobin": 8.0,
  "packed_cell_volume": 25,
  "white_blood_cell_count": 12000,
  "red_blood_cell_count": 3.2,
  "hypertension": 1,
  "diabetes_mellitus": 1,
  "coronary_artery_disease": 0,
  "appetite": 0,
  "anemia": 1,
  "pedal_edema": 1,
  "pus_cell": 1,
  "pus_cell_clumps": 0,
  "bacteria": 0
}

```
## 🎓 Use Cases
Academic / Semester Project

Healthcare ML demonstration

Portfolio project for ML / AI roles

Clinical decision support prototype

## ⚠️ Disclaimer
This project is for educational and research purposes only.
It must not be used as a replacement for professional medical diagnosis.

## 🙌 Author
Muhammad Furqan
AI / Machine Learning Enthusiast
Full Stack Developer

## ⭐ Support
If you like this project:

Give it a ⭐ on GitHub

Fork it

Improve it

Share it 🚀

yaml
Copy code

---

>>>>>>> 7d3a5be (Initial commit: CKD Prediction ML App)
