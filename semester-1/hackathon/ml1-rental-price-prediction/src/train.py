"""
Semester 1 | ML1 Hackathon — Rental Price Prediction
Training: compare Linear Regression, Ridge, Lasso. Save best submission.
"""

import os
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.pipeline import Pipeline
from sklearn.model_selection import cross_val_score

from preprocess import load_and_merge, engineer_features, get_xy, build_preprocessor

TRAIN   = "../data/train.csv"
TEST    = "../data/test.csv"
RENT    = "../data/avg_rent.csv"
DIST    = "../data/dist_from_city_centre.csv"
OUTDIR  = "../submissions"
os.makedirs(OUTDIR, exist_ok=True)


def train():
    train_df, test_df = load_and_merge(TRAIN, TEST, RENT, DIST)
    train_df = engineer_features(train_df)
    test_df  = engineer_features(test_df)

    X_train, y_train = get_xy(train_df)
    X_test,  _       = get_xy(test_df)
    y_log = np.log1p(y_train)

    prep = build_preprocessor()
    models = {
        "LinearRegression": LinearRegression(),
        "Ridge":            Ridge(alpha=10),
        "Lasso":            Lasso(alpha=0.1, max_iter=5000),
    }

    best_name, best_pipe, best_rmse = None, None, float("inf")
    for name, model in models.items():
        pipe = Pipeline([("prep", prep), ("model", model)])
        scores = cross_val_score(pipe, X_train, y_log,
                                 scoring="neg_root_mean_squared_error", cv=5)
        cv_rmse = -scores.mean()
        print(f"{name:20s} | CV RMSE: {cv_rmse:.4f} ± {scores.std():.4f}")
        if cv_rmse < best_rmse:
            best_rmse, best_name, best_pipe = cv_rmse, name, pipe

    print(f"\nBest model: {best_name}")
    best_pipe.fit(X_train, y_log)
    preds = np.expm1(best_pipe.predict(X_test))

    out = pd.DataFrame({"id": test_df.get("id", range(len(preds))), "price": preds})
    out.to_csv(f"{OUTDIR}/submission.csv", index=False)
    print(f"Submission saved.")


if __name__ == "__main__":
    train()
