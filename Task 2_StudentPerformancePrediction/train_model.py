"""
train_model.py
----------------
Trains a machine learning model to predict student performance
(Pass/Fail) based on study habits and academic history.

Run this script once to (re)generate:
    - model.pkl              (trained RandomForestClassifier)
    - scaler.pkl              (fitted StandardScaler)
    - images/accuracy.png
    - images/confusion_matrix.png
    - images/study_hours_chart.png
"""

import pickle
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report,
)

DATA_PATH = "student_performance.csv"
MODEL_PATH = "model.pkl"
SCALER_PATH = "scaler.pkl"
IMAGES_DIR = "images"

FEATURES = [
    "Study_Hours",
    "Attendance",
    "Previous_Score",
    "Sleep_Hours",
    "Extracurricular",
    "Participation",
]
TARGET = "Result"


def main():
    # ------------------------------------------------------------------
    # 1. Load data
    # ------------------------------------------------------------------
    df = pd.read_csv(DATA_PATH)
    print(f"Loaded dataset: {df.shape[0]} rows, {df.shape[1]} columns")

    X = df[FEATURES]
    y = df[TARGET].map({"Fail": 0, "Pass": 1})

    # ------------------------------------------------------------------
    # 2. Train / test split
    # ------------------------------------------------------------------
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # ------------------------------------------------------------------
    # 3. Scale features
    # ------------------------------------------------------------------
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # ------------------------------------------------------------------
    # 4. Train model
    # ------------------------------------------------------------------
    model = RandomForestClassifier(
        n_estimators=200, max_depth=6, random_state=42
    )
    model.fit(X_train_scaled, y_train)

    # ------------------------------------------------------------------
    # 5. Evaluate
    # ------------------------------------------------------------------
    y_pred = model.predict(X_test_scaled)
    acc = accuracy_score(y_test, y_pred)
    print(f"Test Accuracy: {acc * 100:.2f}%")
    print("\nClassification Report:\n", classification_report(
        y_test, y_pred, target_names=["Fail", "Pass"]))

    # ------------------------------------------------------------------
    # 6. Save model + scaler
    # ------------------------------------------------------------------
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)
    with open(SCALER_PATH, "wb") as f:
        pickle.dump(scaler, f)
    print(f"Saved model to {MODEL_PATH} and scaler to {SCALER_PATH}")

    # ------------------------------------------------------------------
    # 7. Visualizations
    # ------------------------------------------------------------------
    sns.set_style("whitegrid")

    # 7a. Accuracy bar chart (train vs test)
    train_acc = accuracy_score(y_train, model.predict(X_train_scaled))
    plt.figure(figsize=(6, 5))
    bars = plt.bar(
        ["Train Accuracy", "Test Accuracy"],
        [train_acc * 100, acc * 100],
        color=["#4C72B0", "#55A868"],
    )
    plt.ylim(0, 100)
    plt.ylabel("Accuracy (%)")
    plt.title("Model Accuracy")
    for bar in bars:
        h = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, h + 1,
                  f"{h:.2f}%", ha="center", fontweight="bold")
    plt.tight_layout()
    plt.savefig(f"{IMAGES_DIR}/accuracy.png", dpi=150)
    plt.close()

    # 7b. Confusion matrix heatmap
    cm = confusion_matrix(y_test, y_pred)
    plt.figure(figsize=(5.5, 5))
    sns.heatmap(
        cm, annot=True, fmt="d", cmap="Blues",
        xticklabels=["Fail", "Pass"], yticklabels=["Fail", "Pass"],
    )
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.title("Confusion Matrix")
    plt.tight_layout()
    plt.savefig(f"{IMAGES_DIR}/confusion_matrix.png", dpi=150)
    plt.close()

    # 7c. Study hours vs Result scatter/box chart
    plt.figure(figsize=(6.5, 5))
    sns.boxplot(x=TARGET, y="Study_Hours", data=df, palette=["#C44E52", "#55A868"])
    sns.stripplot(x=TARGET, y="Study_Hours", data=df, color="black", alpha=0.35, jitter=0.2)
    plt.title("Study Hours vs Result")
    plt.xlabel("Result")
    plt.ylabel("Study Hours / day")
    plt.tight_layout()
    plt.savefig(f"{IMAGES_DIR}/study_hours_chart.png", dpi=150)
    plt.close()

    print(f"Saved charts to {IMAGES_DIR}/")


if __name__ == "__main__":
    main()
