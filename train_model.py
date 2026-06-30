"""
train_model.py
Trains a Logistic Regression classifier to detect fake job postings.
Dataset: fake_job_postings.csv from Kaggle
(https://www.kaggle.com/datasets/shivamb/real-or-fake-fake-jobposting-prediction)

Run: python train_model.py
Outputs: model/model.pkl, model/vectorizer.pkl, model/metrics.json
"""

import pandas as pd
import numpy as np
import re
import json
import pickle
import os

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report, roc_auc_score
)

DATA_PATH = "data/fake_job_postings.csv"
MODEL_DIR = "model"
os.makedirs(MODEL_DIR, exist_ok=True)


def clean_text(text):
    """Basic text cleaning: lowercase, remove HTML tags, special chars, extra whitespace."""
    if pd.isna(text):
        return ""
    text = str(text).lower()
    text = re.sub(r"<[^>]+>", " ", text)          # remove HTML tags
    text = re.sub(r"http\S+|www\S+", " ", text)   # remove URLs
    text = re.sub(r"[^a-z\s]", " ", text)          # keep only letters
    text = re.sub(r"\s+", " ", text).strip()
    return text


def load_and_prepare(path):
    print(f"Loading dataset from {path} ...")
    df = pd.read_csv(path)
    print(f"Loaded {len(df)} rows.")

    # Combine relevant text fields into one feature
    text_cols = ["title", "company_profile", "description", "requirements", "benefits"]
    for col in text_cols:
        if col not in df.columns:
            df[col] = ""
        df[col] = df[col].fillna("")

    df["full_text"] = (
        df["title"] + " " +
        df["company_profile"] + " " +
        df["description"] + " " +
        df["requirements"] + " " +
        df["benefits"]
    )

    df["clean_text"] = df["full_text"].apply(clean_text)

    # Target column
    if "fraudulent" not in df.columns:
        raise ValueError("Expected 'fraudulent' column not found in dataset.")

    df = df[df["clean_text"].str.len() > 0]  # drop empty rows
    return df


def main():
    df = load_and_prepare(DATA_PATH)

    X = df["clean_text"]
    y = df["fraudulent"].astype(int)

    print(f"Class balance -> Real: {(y==0).sum()}  Fake: {(y==1).sum()}")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    print("Vectorizing text with TF-IDF...")
    vectorizer = TfidfVectorizer(
        max_features=8000,
        ngram_range=(1, 2),
        stop_words="english",
        min_df=2
    )
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    print("Training Logistic Regression model...")
    model = LogisticRegression(
        max_iter=1000,
        class_weight="balanced",   # handles class imbalance (few fake postings)
        C=1.0,
        random_state=42
    )
    model.fit(X_train_vec, y_train)

    # Evaluate
    y_pred = model.predict(X_test_vec)
    y_proba = model.predict_proba(X_test_vec)[:, 1]

    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    auc = roc_auc_score(y_test, y_proba)
    cm = confusion_matrix(y_test, y_pred).tolist()

    print("\n========== MODEL EVALUATION ==========")
    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1 Score:  {f1:.4f}")
    print(f"ROC-AUC:   {auc:.4f}")
    print("\nConfusion Matrix (rows=actual, cols=predicted):")
    print("           Pred Real   Pred Fake")
    print(f"Actual Real   {cm[0][0]:<10} {cm[0][1]}")
    print(f"Actual Fake   {cm[1][0]:<10} {cm[1][1]}")
    print("\nFull classification report:")
    print(classification_report(y_test, y_pred, target_names=["Real", "Fake"]))

    # Save model + vectorizer
    with open(os.path.join(MODEL_DIR, "model.pkl"), "wb") as f:
        pickle.dump(model, f)
    with open(os.path.join(MODEL_DIR, "vectorizer.pkl"), "wb") as f:
        pickle.dump(vectorizer, f)

    # Save metrics for the README / resume / app display
    metrics = {
        "accuracy": round(accuracy, 4),
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1_score": round(f1, 4),
        "roc_auc": round(auc, 4),
        "confusion_matrix": cm,
        "train_size": len(X_train),
        "test_size": len(X_test),
        "total_samples": len(df),
        "fake_count": int((y == 1).sum()),
        "real_count": int((y == 0).sum()),
    }
    with open(os.path.join(MODEL_DIR, "metrics.json"), "w") as f:
        json.dump(metrics, f, indent=2)

    print(f"\nModel, vectorizer, and metrics saved to '{MODEL_DIR}/'")


if __name__ == "__main__":
    main()
