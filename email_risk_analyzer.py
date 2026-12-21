
import tkinter as tk
from tkinter import messagebox
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline


# -------- LOAD DATASET --------

try:
    data = pd.read_csv("sample_emails.csv")

    X = data["email"]
    y = data["label"]

except Exception as error:
    print("Dataset loading error:", error)
    raise SystemExit


# -------- TRAIN MACHINE LEARNING MODEL --------

model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", MultinomialNB())
])

model.fit(X, y)


# -------- EMAIL ANALYSIS --------

def analyze_email():

    email_text = email_input.get("1.0", tk.END).strip()

    if not email_text:
        messagebox.showwarning("Warning", "Enter email content!")
        return

    prediction = model.predict([email_text])[0]

    probabilities = model.predict_proba([email_text])[0]
    classes = model.classes_

    probability_dict = dict(zip(classes, probabilities))

    phishing_score = probability_dict.get("Phishing", 0)
    spam_score = probability_dict.get("Spam", 0)

    risk_score = round((phishing_score + 0.5 * spam_score) * 100)

    if prediction == "Phishing":
        risk_level = "HIGH RISK - PHISHING"
        result_color = "#FF4444"

    elif prediction == "Spam":
        risk_level = "MEDIUM RISK - SPAM"
        result_color = "#FFA500"

    else:
        risk_level = "LOW RISK - SAFE"
        result_color = "#00FF99"

    result_label.config(
        text=f"Prediction: {prediction}\n"
             f"Risk Score: {risk_score}%\n"
             f"{risk_level}",
        fg=result_color
    )

    details = "\n".join(
        f"{name}: {probability * 100:.2f}%"
        for name, probability in probability_dict.items()
    )

    details_label.config(
        text="MODEL PROBABILITIES\n\n" + details
    )


# -------- GUI DESIGN --------

root = tk.Tk()
root.title("Email Risk Analyzer - ML")
root.geometry("750x620")
root.configure(bg="#101827")

title = tk.Label(
    root,
    text="EMAIL RISK ANALYZER",
    font=("Arial", 23, "bold"),
    bg="#101827",
    fg="#00D9FF"
)
title.pack(pady=20)

subtitle = tk.Label(
    root,
    text="Machine Learning Based Email Detection",
    font=("Arial", 11),
    bg="#101827",
    fg="white"
)
subtitle.pack()

tk.Label(
    root,
    text="Enter Email Content:",
    font=("Arial", 13, "bold"),
    bg="#101827",
    fg="white"
).pack(pady=15)

email_input = tk.Text(
    root,
    height=9,
    width=75,
    font=("Arial", 11)
)
email_input.pack(pady=5)

analyze_button = tk.Button(
    root,
    text="ANALYZE EMAIL",
    command=analyze_email,
    font=("Arial", 12, "bold"),
    bg="#007BFF",
    fg="white",
    padx=25,
    pady=10
)
analyze_button.pack(pady=15)

result_label = tk.Label(
    root,
    text="Prediction: Waiting...",
    font=("Arial", 16, "bold"),
    bg="#101827",
    fg="#00FF99"
)
result_label.pack(pady=15)

details_label = tk.Label(
    root,
    text="Model probabilities will appear here.",
    font=("Arial", 12),
    bg="#101827",
    fg="white",
    justify="left"
)
details_label.pack(pady=10)

root.mainloop()