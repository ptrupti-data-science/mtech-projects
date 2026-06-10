"""
Semester 2 | ML2 Hackathon — Employee Attrition
Training pipeline with SMOTE and model comparison.
"""

import os
import numpy as np
import pandas as pd
import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import classification_report, roc_auc_score
from imblearn.over_sampling import SMOTE
from imblearn.pipeline import Pipeline as ImbPipeline

from preprocess import load_data, clean, get_xy, build_preprocessor

TRAIN  = "../data/Train_Dataset.csv"
TEST   = "../data/Test_Dataset.csv"
OUTDIR = "../submissions"
os.makedirs(OUTDIR, exist_ok=True)


def train():
    train_df, test_df = load_data(TRAIN, TEST)
    train_df = clean(train_df)
    test_df  = clean(test_df)

    X_train, y_train, num_feats, cat_feats = get_xy(train_df)
    X_test,  _,       _,         _         = get_xy(test_df)

    preprocessor = build_preprocessor(num_feats, cat_feats)

    models = {
        "LogisticRegression":  LogisticRegression(max_iter=1000, random_state=42),
        "RandomForest":        RandomForestClassifier(n_estimators=300, random_state=42, n_jobs=-1),
        "GradientBoosting":    GradientBoostingClassifier(n_estimators=200, learning_rate=0.05, random_state=42),
    }

    best_name, best_pipe, best_auc = None, None, 0

    X_tr, X_val, y_tr, y_val = train_test_split(X_train, y_train, test_size=0.2, random_state=42, stratify=y_train)

    for name, model in models.items():
        pipe = ImbPipeline([
            ("preprocessor", preprocessor),
            ("smote", SMOTE(random_state=42)),
            ("model", model),
        ])
        pipe.fit(X_tr, y_tr)
        proba = pipe.predict_proba(X_val)[:, 1]
        preds = pipe.predict(X_val)
        auc   = roc_auc_score(y_val, proba)
        print(f"\n--- {name} | AUC: {auc:.4f} ---")
        print(classification_report(y_val, preds, target_names=["No Attrition", "Attrition"]))

        if auc > best_auc:
            best_auc, best_name, best_pipe = auc, name, pipe

    print(f"\nBest: {best_name} (AUC: {best_auc:.4f})")
    best_pipe.fit(X_train, y_train)
    preds_test = best_pipe.predict(X_test)

    sub = pd.DataFrame({"EmployeeNumber": test_df.get("EmployeeNumber", range(len(preds_test))),
                        "Attrition": preds_test})
    sub.to_csv(f"{OUTDIR}/submission.csv", index=False)
    print(f"Submission saved.")


if __name__ == "__main__":
    train()
