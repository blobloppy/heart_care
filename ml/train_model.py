import json
import os
import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# 1. Load Dataset
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "dataset", "heart.csv")
MODEL_PATH = os.path.join(BASE_DIR, "ml", "heart_disease_model.joblib")
METRICS_PATH = os.path.join(BASE_DIR, "ml", "model_metrics.json")

df = pd.read_csv(DATA_PATH)
print(f"Jumlah baris & kolom dataset: {df.shape}")

# 2. Data Cleaning (Soal 1a)
# Nilai 0 pada RestingBP dan Cholesterol secara klinis merupakan data kosong/tidak valid
df["RestingBP"] = df["RestingBP"].replace(0, np.nan)
df["Cholesterol"] = df["Cholesterol"].replace(0, np.nan)

# Pisahkan fitur (X) dan target (y)
X = df.drop("HeartDisease", axis=1)
y = df["HeartDisease"]

# Definisi kolom numerik dan kategorikal
numeric_features = ["Age", "RestingBP", "Cholesterol", "FastingBS", "MaxHR", "Oldpeak"]
categorical_features = ["Sex", "ChestPainType", "RestingECG", "ExerciseAngina", "ST_Slope"]

# 3. Split Data Training (80%) dan Testing (20%)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 4. Pipeline Preprocessing & Model Random Forest
numeric_transformer = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ]
)

categorical_transformer = Pipeline(
    steps=[
        ("onehot", OneHotEncoder(handle_unknown="ignore")),
    ]
)

preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features),
    ]
)

model_pipeline = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "classifier",
            RandomForestClassifier(
                n_estimators=200,
                max_depth=10,
                min_samples_split=4,
                random_state=42,
            ),
        ),
    ]
)

# 5. Training Model
model_pipeline.fit(X_train, y_train)

# 6. Testing & Evaluasi Model (Soal 1b)
y_pred = model_pipeline.predict(X_test)
y_proba = model_pipeline.predict_proba(X_test)[:, 1]

metrics = {
    "algorithm": "Random Forest Classifier",
    "total_samples": int(len(df)),
    "train_samples": int(len(X_train)),
    "test_samples": int(len(X_test)),
    "accuracy": round(float(accuracy_score(y_test, y_pred)) * 100, 2),
    "precision": round(float(precision_score(y_test, y_pred)) * 100, 2),
    "recall": round(float(recall_score(y_test, y_pred)) * 100, 2),
    "f1_score": round(float(f1_score(y_test, y_pred)) * 100, 2),
    "roc_auc": round(float(roc_auc_score(y_test, y_proba)) * 100, 2),
}

print("\n=== HASIL EVALUASI MODEL (DATA TESTING) ===")
print(f"Accuracy  : {metrics['accuracy']}%")
print(f"Precision : {metrics['precision']}%")
print(f"Recall    : {metrics['recall']}%")
print(f"F1-Score  : {metrics['f1_score']}%")
print(f"ROC-AUC   : {metrics['roc_auc']}%")
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=["Normal (0)", "Heart Disease (1)"]))

# 7. Simpan Model & Metrik (Soal 1c)
joblib.dump(model_pipeline, MODEL_PATH)
with open(METRICS_PATH, "w", encoding="utf-8") as f:
    json.dump(metrics, f, indent=4)

print(f"\nModel berhasil disimpan ke: {MODEL_PATH}")
print(f"Metrik berhasil disimpan ke: {METRICS_PATH}")