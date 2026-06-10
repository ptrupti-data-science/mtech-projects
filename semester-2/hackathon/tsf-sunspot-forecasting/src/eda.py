"""
Semester 2 | TSF Hackathon — Sunspot Forecasting
EDA utilities: stationarity tests, ACF/PACF plots, decomposition.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.stattools import adfuller
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf


def adf_test(series: pd.Series, label: str = "Series"):
    result = adfuller(series.dropna())
    print(f"\nADF Test — {label}")
    print(f"  ADF Statistic : {result[0]:.4f}")
    print(f"  p-value       : {result[1]:.4f}")
    print(f"  {'Stationary ✓' if result[1] < 0.05 else 'Non-stationary — differencing needed'}")
    return result[1]


def plot_series(series: pd.Series, title: str = "Time Series"):
    fig, ax = plt.subplots(figsize=(14, 4))
    series.plot(ax=ax, color="steelblue")
    ax.set_title(title, fontsize=14, fontweight="bold")
    ax.set_xlabel("Date")
    ax.set_ylabel("Value")
    plt.tight_layout()
    plt.show()


def decompose_series(series: pd.Series, period: int = 12, model: str = "additive"):
    result = seasonal_decompose(series, model=model, period=period)
    fig = result.plot()
    fig.set_size_inches(14, 8)
    plt.tight_layout()
    plt.show()
    return result


def plot_acf_pacf(series: pd.Series, lags: int = 50):
    fig, axes = plt.subplots(1, 2, figsize=(14, 4))
    plot_acf(series.dropna(),  lags=lags, ax=axes[0])
    plot_pacf(series.dropna(), lags=lags, ax=axes[1])
    axes[0].set_title("ACF")
    axes[1].set_title("PACF")
    plt.tight_layout()
    plt.show()


def difference_series(series: pd.Series, order: int = 1) -> pd.Series:
    diff = series.copy()
    for _ in range(order):
        diff = diff.diff().dropna()
    return diff
