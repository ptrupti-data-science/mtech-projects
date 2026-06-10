"""
Semester 2 | NLP Hackathon — Disaster Tweet Classification
Train and generate submission.
"""

import os
import pandas as pd
import joblib
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.pipeline import Pipeline
from sklearn.model_selection import cross_val_score
from sklearn.metrics import f1_score

from preprocess import load_data, build_vectorizer

TRAIN  = "../data/train.csv"
TEST   = "../data/test.csv"
OUTDIR = "../submissions"
os.makedirs(OUTDIR, exist_ok=True)


def train():
    train_df, test_df = load_data(TRAIN, TEST)
    X_train, y_train = train_df["clean_text"], train_df["target"]
    X_test = test_df["clean_text"]

    vectorizer = build_vectorizer()

    models = {
        "NaiveBayes":         MultinomialNB(),
        "LogisticRegression": LogisticRegression(C=1.0, max_iter=1000, random_state=42),
        "LinearSVC":          LinearSVC(C=1.0, max_iter=2000, random_state=42),
    }

    best_name, best_pipe, best_f1 = None, None, 0

    for name, model in models.items():
        pipe = Pipeline([("tfidf", vectorizer), ("model", model)])
        scores = cross_val_score(pipe, X_train, y_train, scoring="f1", cv=5)
        f1 = scores.mean()
        print(f"{name:20s} | CV F1: {f1:.4f} ± {scores.std():.4f}")
        if f1 > best_f1:
            best_f1, best_name, best_pipe = f1, name, pipe

    print(f"\nBest: {best_name} (F1: {best_f1:.4f})")
    best_pipe.fit(X_train, y_train)
    preds = best_pipe.predict(X_test)

    sub = pd.DataFrame({"id": test_df["id"], "target": preds})
    sub.to_csv(f"{OUTDIR}/submission.csv", index=False)
    print("Submission saved.")


if __name__ == "__main__":
    train()
