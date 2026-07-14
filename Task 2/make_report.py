from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak
)

styles = getSampleStyleSheet()
title_style = ParagraphStyle("TitleCustom", parent=styles["Title"], fontSize=24, textColor=colors.HexColor("#4a2f7a"))
h1 = ParagraphStyle("H1Custom", parent=styles["Heading1"], textColor=colors.HexColor("#4a2f7a"), spaceBefore=14, spaceAfter=8)
h2 = ParagraphStyle("H2Custom", parent=styles["Heading2"], textColor=colors.HexColor("#764ba2"), spaceBefore=10, spaceAfter=6)
body = ParagraphStyle("BodyCustom", parent=styles["Normal"], fontSize=10.5, leading=15, spaceAfter=8)
caption = ParagraphStyle("Caption", parent=styles["Normal"], fontSize=9, textColor=colors.grey, alignment=1, spaceAfter=14)

doc = SimpleDocTemplate(
    "report/Project_Report.pdf",
    pagesize=A4,
    topMargin=2*cm, bottomMargin=2*cm, leftMargin=2*cm, rightMargin=2*cm
)

story = []

# ---------------- Cover ----------------
story.append(Spacer(1, 4*cm))
story.append(Paragraph("Student Performance Prediction", title_style))
story.append(Spacer(1, 0.5*cm))
story.append(Paragraph("A Machine Learning Based Web Application", styles["Heading3"]))
story.append(Spacer(1, 3*cm))
story.append(Paragraph("Project Report", h1))
story.append(Spacer(1, 6*cm))
story.append(Paragraph("Prepared using Python, scikit-learn, and Flask", body))
story.append(PageBreak())

# ---------------- 1. Introduction ----------------
story.append(Paragraph("1. Introduction", h1))
story.append(Paragraph(
    "Predicting student academic performance early gives educators and institutions "
    "the opportunity to identify at-risk students and intervene before final outcomes "
    "are decided. This project builds a supervised machine learning classifier that "
    "predicts whether a student will Pass or Fail based on measurable behavioral and "
    "academic indicators, and exposes the model through an easy-to-use Flask web "
    "application.", body))

story.append(Paragraph("1.1 Objectives", h2))
story.append(Paragraph(
    "&bull; Build a clean, representative dataset of student behavioral and academic features.<br/>"
    "&bull; Train and evaluate a classification model to predict Pass/Fail outcomes.<br/>"
    "&bull; Visualize model performance and key data relationships.<br/>"
    "&bull; Deploy the trained model behind a simple, responsive web interface.", body))

# ---------------- 2. Dataset ----------------
story.append(Paragraph("2. Dataset", h1))
story.append(Paragraph(
    "The dataset (student_performance.csv) contains 300 student records with six "
    "input features and one target label, Result (Pass/Fail).", body))

data = [
    ["Feature", "Description", "Range"],
    ["Study_Hours", "Average hours studied per day", "0 - 10"],
    ["Attendance", "Class attendance percentage", "40% - 100%"],
    ["Previous_Score", "Score achieved in the previous exam (%)", "30% - 100%"],
    ["Sleep_Hours", "Average hours of sleep per day", "4 - 9"],
    ["Extracurricular", "Participation in extracurricular activities", "0 (No) / 1 (Yes)"],
    ["Participation", "Class participation score", "0 - 10"],
    ["Result", "Target label", "Pass / Fail"],
]
tbl = Table(data, colWidths=[3.3*cm, 8*cm, 3.7*cm])
tbl.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#4a2f7a")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, -1), 8.7),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#dddddd")),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f5f2fa")]),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("TOPPADDING", (0, 0), (-1, -1), 5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
]))
story.append(tbl)
story.append(Spacer(1, 10))
story.append(Paragraph(
    "Class distribution: 180 students labeled Pass, 120 labeled Fail "
    "(60% / 40% split), giving a reasonably balanced classification task.", body))

# ---------------- 3. Methodology ----------------
story.append(Paragraph("3. Methodology", h1))
story.append(Paragraph("3.1 Preprocessing", h2))
story.append(Paragraph(
    "All six numeric/binary features were standardized using scikit-learn's "
    "StandardScaler so that features on different scales (e.g. hours vs. percentages) "
    "contribute proportionally during model training. The dataset was split into "
    "training (80%) and testing (20%) sets using a stratified split to preserve the "
    "Pass/Fail ratio in both sets.", body))

story.append(Paragraph("3.2 Model Selection", h2))
story.append(Paragraph(
    "A Random Forest Classifier (200 trees, max depth 6) was selected for its strong "
    "baseline performance on tabular data, resistance to overfitting relative to a "
    "single decision tree, and ability to rank feature importance.", body))

story.append(Paragraph("3.3 Web Application", h2))
story.append(Paragraph(
    "The trained model and scaler are serialized with pickle (model.pkl, scaler.pkl) "
    "and loaded once at application startup. A Flask app exposes two routes: a form "
    "page (GET /) for entering student details, and a prediction route (POST /predict) "
    "that returns the predicted outcome along with the model's confidence.", body))

# ---------------- 4. Results ----------------
story.append(PageBreak())
story.append(Paragraph("4. Results & Evaluation", h1))

story.append(Paragraph(
    "The model achieved a test accuracy of approximately 85%. Precision, recall, and "
    "F1-score for both classes are summarized below.", body))

metrics = [
    ["Class", "Precision", "Recall", "F1-Score", "Support"],
    ["Fail", "0.94", "0.67", "0.78", "24"],
    ["Pass", "0.81", "0.97", "0.89", "36"],
    ["Accuracy", "", "", "0.85", "60"],
]
mtbl = Table(metrics, colWidths=[3*cm, 3*cm, 3*cm, 3*cm, 3*cm])
mtbl.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#4a2f7a")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, -1), 9),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#dddddd")),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f5f2fa")]),
    ("ALIGN", (1, 0), (-1, -1), "CENTER"),
    ("TOPPADDING", (0, 0), (-1, -1), 5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
]))
story.append(mtbl)
story.append(Spacer(1, 16))

story.append(Paragraph("4.1 Accuracy Chart", h2))
story.append(Image("images/accuracy.png", width=11*cm, height=9*cm))
story.append(Paragraph("Figure 1: Training vs. Testing accuracy of the Random Forest model.", caption))

story.append(Paragraph("4.2 Confusion Matrix", h2))
story.append(Image("images/confusion_matrix.png", width=10*cm, height=9*cm))
story.append(Paragraph("Figure 2: Confusion matrix on the held-out test set.", caption))

story.append(PageBreak())
story.append(Paragraph("4.3 Study Hours vs. Result", h2))
story.append(Image("images/study_hours_chart.png", width=11.5*cm, height=9*cm))
story.append(Paragraph("Figure 3: Distribution of daily study hours for Pass vs. Fail students, "
                        "showing a clear positive relationship between study time and passing.", caption))

# ---------------- 5. Conclusion ----------------
story.append(Paragraph("5. Conclusion & Future Work", h1))
story.append(Paragraph(
    "The Random Forest classifier reliably distinguishes passing from failing students "
    "using a small set of easily collected features, achieving 85% test accuracy. Study "
    "hours and previous exam scores emerged as the most influential predictors. The "
    "accompanying Flask application makes the model accessible through a simple form-based "
    "interface, allowing non-technical users to obtain instant predictions.", body))
story.append(Paragraph(
    "Future improvements could include collecting real-world student data, adding more "
    "granular performance categories (e.g. Grade A-F instead of Pass/Fail), incorporating "
    "socio-economic or psychological factors, and deploying the app to a production-grade "
    "server with user authentication and result history tracking.", body))

doc.build(story)
print("Report generated at report/Project_Report.pdf")
