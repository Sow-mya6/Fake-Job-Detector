"""
app.py
Flask web app for the Fake Job Posting Detector.
Loads the trained model + vectorizer, serves a UI, and predicts on user input.

Run: python app.py
"""

from flask import Flask, render_template, request, jsonify
import pickle
import re
import json
import os

app = Flask(__name__)

MODEL_DIR = "model"

# Load model, vectorizer, metrics at startup
with open(os.path.join(MODEL_DIR, "model.pkl"), "rb") as f:
    model = pickle.load(f)

with open(os.path.join(MODEL_DIR, "vectorizer.pkl"), "rb") as f:
    vectorizer = pickle.load(f)

with open(os.path.join(MODEL_DIR, "metrics.json"), "r") as f:
    metrics = json.load(f)

# Common red-flag phrases seen in fake postings (for explainability in the UI)
RED_FLAG_PATTERNS = [
    (r"\bwork from home\b.{0,20}\b(no experience|easy money|quick cash)\b", "Vague 'work from home, easy money' language"),
    (r"\bwire transfer\b", "Mentions wire transfer (common scam tactic)"),
    (r"\bprocessing fee\b|\bregistration fee\b|\btraining fee\b", "Asks for an upfront fee"),
    (r"\bgoogle hangout\b|\btelegram\b|\bwhatsapp only\b", "Interview only via informal chat apps"),
    (r"\bguaranteed income\b|\bearn \$?\d+.{0,10}per (day|week)\b", "Unrealistic guaranteed earnings claim"),
    (r"\bno interview\b|\bno experience needed\b.{0,15}\bhigh pay\b", "No interview but high pay promised"),
    (r"\bsend.{0,10}(bank details|ssn|social security|passport)\b", "Asks for sensitive personal/financial info upfront"),
]


def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"http\S+|www\S+", " ", text)
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def find_red_flags(raw_text):
    text_lower = raw_text.lower()
    found = []
    for pattern, label in RED_FLAG_PATTERNS:
        if re.search(pattern, text_lower):
            found.append(label)
    return found


@app.route("/")
def home():
    return render_template("index.html", metrics=metrics)


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    job_text = data.get("job_text", "").strip()

    if not job_text:
        return jsonify({"error": "Please paste a job posting to analyze."}), 400

    cleaned = clean_text(job_text)
    vec = vectorizer.transform([cleaned])

    prediction = model.predict(vec)[0]
    proba = model.predict_proba(vec)[0]
    fake_confidence = round(float(proba[1]) * 100, 1)
    real_confidence = round(float(proba[0]) * 100, 1)

    red_flags = find_red_flags(job_text)

    result = {
        "prediction": "Fake" if prediction == 1 else "Real",
        "fake_confidence": fake_confidence,
        "real_confidence": real_confidence,
        "red_flags": red_flags,
    }
    return jsonify(result)


@app.route("/metrics")
def get_metrics():
    return jsonify(metrics)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
