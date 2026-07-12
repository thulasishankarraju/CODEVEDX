# 🎓 Student Performance Prediction

A machine learning web application that predicts whether a student will
**Pass** or **Fail** based on study habits, attendance, previous academic
performance, sleep, extracurricular involvement, and class participation.

Built with **scikit-learn** (Random Forest Classifier) and served through a
**Flask** web app with a clean, responsive UI.

---

## 📁 Project Structure

```
StudentPerformancePrediction/
│
├── app.py                     # Flask application (routes)
├── train_model.py             # Trains the model & generates charts
├── predict.py                 # Loads model/scaler & runs predictions
├── requirements.txt           # Python dependencies
├── README.md                  # This file
├── student_performance.csv    # Training dataset
├── model.pkl                  # Trained RandomForestClassifier
├── scaler.pkl                 # Fitted StandardScaler
│
├── templates/
│   ├── index.html              # Input form page
│   └── result.html             # Prediction result page
│
├── static/
│   └── style.css               # App styling
│
├── images/
│   ├── accuracy.png            # Train vs test accuracy chart
│   ├── confusion_matrix.png    # Confusion matrix heatmap
│   └── study_hours_chart.png   # Study hours vs result boxplot
│
└── report/
    └── Project_Report.pdf      # Full written project report
```

---

## ⚙️ Setup & Installation

1. **Clone / extract** the project folder and move into it:
   ```bash
   cd StudentPerformancePrediction
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 Usage

### 1. (Optional) Retrain the model
The repo already ships with a trained `model.pkl` and `scaler.pkl`, but you
can regenerate them (and the chart images) at any time:

```bash
python train_model.py
```

This reads `student_performance.csv`, trains a `RandomForestClassifier`,
prints accuracy/classification metrics, and saves:
- `model.pkl`, `scaler.pkl`
- `images/accuracy.png`, `images/confusion_matrix.png`, `images/study_hours_chart.png`

### 2. Run the web app

```bash
python app.py
```

Then open your browser at **http://127.0.0.1:5000/**.

Fill in the student's:
- Study Hours / day
- Attendance (%)
- Previous Exam Score (%)
- Sleep Hours / day
- Extracurricular Activities (Yes/No)
- Class Participation (0–10)

Click **Predict Performance** to see the Pass/Fail result along with the
model's confidence score.

### 3. Predict from Python directly

```python
from predict import predict_performance

result = predict_performance(
    study_hours=6.5,
    attendance=88,
    previous_score=75,
    sleep_hours=7,
    extracurricular=1,
    participation=8,
)
print(result)
# {'result': 'Pass', 'confidence': 96.29, 'pass_probability': 96.29}
```

---

## 🧠 Model Details

| Item | Value |
|---|---|
| Algorithm | Random Forest Classifier (200 trees, max depth 6) |
| Features | Study Hours, Attendance, Previous Score, Sleep Hours, Extracurricular, Participation |
| Target | Result (Pass / Fail) |
| Preprocessing | StandardScaler |
| Train/Test Split | 80% / 20% (stratified) |
| Test Accuracy | ~85% |

See `report/Project_Report.pdf` for the full write-up, methodology, and
evaluation charts.

---

## 🛠️ Tech Stack

- **Python 3**
- **Flask** – web framework
- **scikit-learn** – model training & inference
- **pandas / numpy** – data handling
- **matplotlib / seaborn** – visualizations
- **HTML5 / CSS3** – frontend

---

## 📌 Notes

- `student_performance.csv` is a synthetically generated dataset intended
  for demonstration/learning purposes.
- To use your own dataset, replace `student_performance.csv` with the same
  column structure (`Study_Hours, Attendance, Previous_Score, Sleep_Hours,
  Extracurricular, Participation, Result`) and re-run `train_model.py`.

---

## 📄 License

This project is provided for educational purposes. Feel free to modify and
extend it.
