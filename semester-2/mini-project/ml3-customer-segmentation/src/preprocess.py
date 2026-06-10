"""
Semester 2 | ML3 Mini Project — Customer Segmentation
Data loading, cleaning, and RFM feature engineering.
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler


def load_data(filepath: str) -> pd.DataFrame:
    df = pd.read_csv(filepath)
    print(f"Loaded {df.shape[0]} rows, {df.shape[1]} columns")
    print(df.head())
    return df


def build_rfm(df: pd.DataFrame, customer_col: str, date_col: str,
              amount_col: str, snapshot_date: str = None) -> pd.DataFrame:
    """
    Build RFM (Recency, Frequency, Monetary) features per customer.
    snapshot_date: reference date for recency, defaults to max date + 1 day.
    """
    df[date_col] = pd.to_datetime(df[date_col])
    if snapshot_date is None:
        snapshot = df[date_col].max() + pd.Timedelta(days=1)
    else:
        snapshot = pd.to_datetime(snapshot_date)

    rfm = df.groupby(customer_col).agg(
        Recency  =(date_col,   lambda x: (snapshot - x.max()).days),
        Frequency=(date_col,   "count"),
        Monetary =(amount_col, "sum")
    ).reset_index()

    print(f"RFM shape: {rfm.shape}")
    print(rfm.describe())
    return rfm


def scale_rfm(rfm: pd.DataFrame, feature_cols=None) -> tuple:
    if feature_cols is None:
        feature_cols = ["Recency", "Frequency", "Monetary"]
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(rfm[feature_cols])
    return X_scaled, scaler, feature_cols
