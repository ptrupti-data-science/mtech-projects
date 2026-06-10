"""
Semester 1 | Python (PDS) Mini Project
Reusable EDA utilities for mobile phones market analysis.
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


def load_and_clean(filepath: str) -> pd.DataFrame:
    df = pd.read_csv(filepath)
    df.drop(columns=[c for c in ["Unnamed: 0"] if c in df.columns], inplace=True)
    df["release_date"] = pd.to_datetime(df["release_date"], format="%b-%y", errors="coerce")
    df["price_range"] = pd.cut(
        df["best_price"],
        bins=[0, 3000, 8000, 20000, np.inf],
        labels=["Budget", "Mid-range", "Premium", "Flagship"]
    )
    df["screen_size_category"] = pd.cut(
        df["screen_size"],
        bins=[0, 5.0, 6.0, 6.5, np.inf],
        labels=["Compact", "Standard", "Large", "XL"]
    )
    print(f"Loaded {df.shape[0]} rows | Missing values: {df.isnull().sum().sum()}")
    return df


def missing_report(df: pd.DataFrame) -> pd.DataFrame:
    m = df.isnull().sum()
    pct = (m / len(df)) * 100
    return pd.DataFrame({"Missing": m, "Pct %": pct}).query("Missing > 0").sort_values("Pct %", ascending=False)


def plot_brand_distribution(df: pd.DataFrame, top_n: int = 15, save_path: str = None):
    top_brands = df["brand_name"].value_counts().head(top_n)
    fig, ax = plt.subplots(figsize=(12, 5))
    sns.barplot(x=top_brands.index, y=top_brands.values, palette="viridis", ax=ax)
    ax.set_title(f"Top {top_n} Brands by Listing Count", fontsize=14, fontweight="bold")
    ax.set_xlabel("Brand"); ax.set_ylabel("Count")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, dpi=150)
    plt.show()


def plot_price_distribution(df: pd.DataFrame, save_path: str = None):
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    axes[0].hist(df["best_price"].dropna(), bins=50, color="steelblue", edgecolor="white")
    axes[0].set_title("Best Price Distribution")
    df["price_range"].value_counts().sort_index().plot(
        kind="bar", ax=axes[1],
        color=["#2ecc71", "#3498db", "#9b59b6", "#e74c3c"], edgecolor="white"
    )
    axes[1].set_title("Price Segment Distribution")
    axes[1].set_xticklabels(axes[1].get_xticklabels(), rotation=0)
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150)
    plt.show()


def plot_correlation_heatmap(df: pd.DataFrame, save_path: str = None):
    cols = ["popularity", "best_price", "sellers_amount", "screen_size", "memory_size", "battery_size"]
    fig, ax = plt.subplots(figsize=(9, 7))
    sns.heatmap(df[cols].corr(), annot=True, fmt=".2f", cmap="coolwarm", ax=ax, square=True)
    ax.set_title("Feature Correlation Heatmap", fontsize=14, fontweight="bold")
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150)
    plt.show()


def plot_os_share(df: pd.DataFrame, save_path: str = None):
    os_counts = df["os"].value_counts()
    fig, ax = plt.subplots(figsize=(7, 7))
    ax.pie(os_counts.values, labels=os_counts.index, autopct="%1.1f%%",
           colors=sns.color_palette("pastel"), startangle=90)
    ax.set_title("OS Market Share", fontsize=14, fontweight="bold")
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150)
    plt.show()
