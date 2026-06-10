"""
Semester 1 | ML1 Hackathon — Rental Price Prediction
Preprocessing: merge datasets, feature engineering, pipeline builder.
"""

import pandas as pd
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer


def load_and_merge(train_path, test_path, avg_rent_path=None, dist_path=None):
    train = pd.read_csv(train_path)
    test  = pd.read_csv(test_path)
    if avg_rent_path:
        avg_rent = pd.read_csv(avg_rent_path)
        train = train.merge(avg_rent, on="location", how="left")
        test  = test.merge(avg_rent, on="location", how="left")
    if dist_path:
        dist = pd.read_csv(dist_path)
        train = train.merge(dist, on="location", how="left")
        test  = test.merge(dist, on="location", how="left")
    print(f"Train: {train.shape} | Test: {test.shape}")
    return train, test


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    for col in ["area", "avg_rent"]:
        if col in df.columns:
            df[f"log_{col}"] = np.log1p(df[col].clip(lower=0))
    return df


def get_xy(df: pd.DataFrame, target: str = "price"):
    X = df.drop(columns=[c for c in [target, "id"] if c in df.columns])
    X = X.select_dtypes(include=[np.number])
    y = df[target] if target in df.columns else None
    return X, y


def build_preprocessor():
    return Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])
