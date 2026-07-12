"""
predict.py
----------------
Loads the trained model + scaler and exposes a simple function to
predict a student's Pass/Fail result (plus probability) from raw
feature values.
"""

import pickle
import numpy as np
import pandas as pd

MODEL_PATH = "model.pkl"
SCALER_PATH = "scaler.pkl"

FEATURE_ORDER = [
    "Study_Hours",
    "Attendance",
    "Previous_Score",
    "Sleep_Hours",
    "Extracurricular",
    "Participation",
]


def load_artifacts(model_path=MODEL_PATH, scaler_path=SCALER_PATH):
    with open(model_path, "rb") as f:
        model = pickle.load(f)
    with open(scaler_path, "rb") as f:
        scaler = pickle.load(f)
    return model, scaler


# Load once at import time so the Flask app doesn't reload on every request
_model, _scaler = load_artifacts()


def predict_performance(study_hours, attendance, previous_score,
                         sleep_hours, extracurricular, participation):
    """
    Predicts whether a student will Pass or Fail.

    Returns a dict with:
        result       -> "Pass" or "Fail"
        probability  -> probability (%) of the predicted class
        pass_probability -> probability (%) of passing
    """
    features = pd.DataFrame([[
        float(study_hours),
        float(attendance),
        float(previous_score),
        float(sleep_hours),
        int(extracurricular),
        float(participation),
    ]], columns=FEATURE_ORDER)

    scaled = _scaler.transform(features)
    pred_class = _model.predict(scaled)[0]
    proba = _model.predict_proba(scaled)[0]  # [P(Fail), P(Pass)]

    result = "Pass" if pred_class == 1 else "Fail"
    confidence = proba[pred_class] * 100
    pass_probability = proba[1] * 100

    return {
        "result": result,
        "confidence": round(confidence, 2),
        "pass_probability": round(pass_probability, 2),
    }


if __name__ == "__main__":
    # Quick manual test
    sample = predict_performance(
        study_hours=6.5,
        attendance=88,
        previous_score=75,
        sleep_hours=7,
        extracurricular=1,
        participation=8,
    )
    print(sample)
