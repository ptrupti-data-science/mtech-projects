"""
Semester 2 | ML2 Hackathon — Employee Attrition
Preprocessing: clean, encode, split features.
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder


def load_data(train_path: str, test_path: str):
    train = pd.read_csv(train_path)
    test  = pd.read_csv(test_path)
    print(f"Train: {train.shape} | Test: {test.shape}")
    return train, test


def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    # Drop columns with no variance or ID-like
    drop_cols = [c for c in ["EmployeeCount", "Over18", "StandardHours", "EmployeeNumber"] if c in df.columns]
    df.drop(columns=drop_cols, inplace=True)
    return df


def get_xy(df: pd.DataFrame, target: str = "Attrition"):
    X = df.drop(columns=[c for c in [target] if c in df.columns])
    y = df[target].map({"Yes": 1, "No": 0}) if target in df.columns else None
    numeric_features     = X.select_dtypes(include=[np.number]).columns.tolist()
    categorical_features = X.select_dtypes(include=["object"]).columns.tolist()
    return X, y, numeric_features, categorical_features


def build_preprocessor(numeric_features, categorical_features):
    num_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler",  StandardScaler()),
    ])
    cat_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ])
    return ColumnTransformer([
        ("num", num_pipe, numeric_features),
        ("cat", cat_pipe, categorical_features),
    ])
