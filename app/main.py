import json
import os
import joblib
import numpy as np
import pandas as pd
from fastapi import Depends, FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import HeartPrediction

# Otomatis membuat tabel di PostgreSQL jika belum ada
Base.metadata.create_all(bind=engine)

app = FastAPI(title="HeartCare AI - Prediksi Risiko Penyakit Jantung")

# Konfigurasi Path Direktori
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATIC_DIR = os.path.join(BASE_DIR, "app", "static")
TEMPLATES_DIR = os.path.join(BASE_DIR, "app", "templates")
MODEL_PATH = os.path.join(BASE_DIR, "ml", "heart_disease_model.joblib")
METRICS_PATH = os.path.join(BASE_DIR, "ml", "model_metrics.json")

os.makedirs(STATIC_DIR, exist_ok=True)
os.makedirs(TEMPLATES_DIR, exist_ok=True)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
templates = Jinja2Templates(directory=TEMPLATES_DIR)

# Load Model AI & Metrik Evaluasi
model = joblib.load(MODEL_PATH)
with open(METRICS_PATH, "r", encoding="utf-8") as f:
    model_metrics = json.load(f)


# 1. Halaman Home (Soal 2i.a)
@app.get("/", response_class=HTMLResponse)
def home_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "active_page": "home",
            "metrics": model_metrics,
        },
    )


# 2. Halaman Prediksi & Read Riwayat Database (Soal 3b)
@app.get("/predict", response_class=HTMLResponse)
def predict_page(
    request: Request,
    status: str | None = None,
    db: Session = Depends(get_db),
):
    records = db.query(HeartPrediction).order_by(HeartPrediction.id.desc()).all()
    return templates.TemplateResponse(
        request=request,
        name="predict.html",
        context={
            "active_page": "predict",
            "records": records,
            "status": status,
        },
    )


# 3. Proses Prediksi AI & Create ke Database (Soal 3a)
@app.post("/predict")
def create_prediction(
    patient_name: str = Form(...),
    age: int = Form(...),
    sex: str = Form(...),
    chest_pain_type: str = Form(...),
    resting_bp: int = Form(...),
    cholesterol: int = Form(...),
    fasting_bs: int = Form(...),
    resting_ecg: str = Form(...),
    max_hr: int = Form(...),
    exercise_angina: str = Form(...),
    oldpeak: float = Form(...),
    st_slope: str = Form(...),
    db: Session = Depends(get_db),
):
    input_df = pd.DataFrame(
        [
            {
                "Age": age,
                "Sex": sex,
                "ChestPainType": chest_pain_type,
                "RestingBP": np.nan if resting_bp == 0 else resting_bp,
                "Cholesterol": np.nan if cholesterol == 0 else cholesterol,
                "FastingBS": fasting_bs,
                "RestingECG": resting_ecg,
                "MaxHR": max_hr,
                "ExerciseAngina": exercise_angina,
                "Oldpeak": oldpeak,
                "ST_Slope": st_slope,
            }
        ]
    )

    pred_class = int(model.predict(input_df)[0])
    pred_proba = float(model.predict_proba(input_df)[0][1]) * 100
    pred_label = (
        "Berisiko Penyakit Jantung" if pred_class == 1 else "Normal / Risiko Rendah"
    )

    new_record = HeartPrediction(
        patient_name=patient_name.strip(),
        age=age,
        sex=sex,
        chest_pain_type=chest_pain_type,
        resting_bp=resting_bp,
        cholesterol=cholesterol,
        fasting_bs=fasting_bs,
        resting_ecg=resting_ecg,
        max_hr=max_hr,
        exercise_angina=exercise_angina,
        oldpeak=oldpeak,
        st_slope=st_slope,
        prediction_result=pred_class,
        prediction_label=pred_label,
        probability=round(pred_proba, 2),
    )

    db.add(new_record)
    db.commit()
    db.refresh(new_record)

    return RedirectResponse(url="/predict?status=created", status_code=303)


# 4. Hapus Data Prediksi dari Database (Soal 3c)
@app.post("/delete/{record_id}")
def delete_prediction(record_id: int, db: Session = Depends(get_db)):
    record = db.query(HeartPrediction).filter(HeartPrediction.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Data tidak ditemukan")

    db.delete(record)
    db.commit()

    return RedirectResponse(url="/predict?status=deleted", status_code=303)


# 5. Halaman Contact Us (Soal 2i.b)
@app.get("/contact", response_class=HTMLResponse)
def contact_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="contact.html",
        context={
            "active_page": "contact",
        },
    )