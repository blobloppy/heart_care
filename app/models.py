from datetime import datetime
from sqlalchemy import Column, DateTime, Float, Integer, String
from app.database import Base


class HeartPrediction(Base):
    __tablename__ = "heart_predictions"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    patient_name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)
    sex = Column(String(5), nullable=False)
    chest_pain_type = Column(String(10), nullable=False)
    resting_bp = Column(Integer, nullable=False)
    cholesterol = Column(Integer, nullable=False)
    fasting_bs = Column(Integer, nullable=False)
    resting_ecg = Column(String(15), nullable=False)
    max_hr = Column(Integer, nullable=False)
    exercise_angina = Column(String(5), nullable=False)
    oldpeak = Column(Float, nullable=False)
    st_slope = Column(String(10), nullable=False)
    prediction_result = Column(Integer, nullable=False)
    prediction_label = Column(String(50), nullable=False)
    probability = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.now, nullable=False)