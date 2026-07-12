"""
app.py
----------------
Flask web application for the Student Performance Prediction project.

Routes:
    GET  /            -> input form (index.html)
    POST /predict      -> runs the model and shows the result (result.html)
"""

from flask import Flask, render_template, request
from predict import predict_performance

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        study_hours = float(request.form["study_hours"])
        attendance = float(request.form["attendance"])
        previous_score = float(request.form["previous_score"])
        sleep_hours = float(request.form["sleep_hours"])
        extracurricular = int(request.form.get("extracurricular", 0))
        participation = float(request.form["participation"])

        prediction = predict_performance(
            study_hours=study_hours,
            attendance=attendance,
            previous_score=previous_score,
            sleep_hours=sleep_hours,
            extracurricular=extracurricular,
            participation=participation,
        )

        inputs = {
            "Study Hours / day": study_hours,
            "Attendance (%)": attendance,
            "Previous Score (%)": previous_score,
            "Sleep Hours / day": sleep_hours,
            "Extracurricular Activities": "Yes" if extracurricular else "No",
            "Participation Score": participation,
        }

        return render_template(
            "result.html",
            result=prediction["result"],
            confidence=prediction["confidence"],
            pass_probability=prediction["pass_probability"],
            inputs=inputs,
        )

    except (ValueError, KeyError) as e:
        return render_template(
            "result.html",
            error=f"Invalid input: {e}. Please go back and check your values.",
        )


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
