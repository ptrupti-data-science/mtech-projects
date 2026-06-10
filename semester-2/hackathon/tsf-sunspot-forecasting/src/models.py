"""
Semester 2 | TSF Hackathon — Sunspot Forecasting
ARIMA, SARIMA, Exponential Smoothing model utilities.
"""

import numpy as np
import pandas as pd
import warnings
warnings.filterwarnings("ignore")

from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from sklearn.metrics import mean_squared_error


def rmse(actual, predicted):
    return np.sqrt(mean_squared_error(actual, predicted))


def fit_arima(train: pd.Series, order=(2, 1, 1)):
    model = ARIMA(train, order=order)
    return model.fit()


def fit_sarima(train: pd.Series, order=(2, 1, 1), seasonal_order=(1, 1, 1, 132)):
    """
    Seasonal period 132 months = 11-year solar cycle.
    Adjust to smaller value (e.g. 12) if compute time is an issue.
    """
    model = SARIMAX(train, order=order, seasonal_order=seasonal_order,
                    enforce_stationarity=False, enforce_invertibility=False)
    return model.fit(disp=False)


def fit_holt_winters(train: pd.Series, seasonal_periods: int = 12):
    model = ExponentialSmoothing(train, trend="add", seasonal="add",
                                 seasonal_periods=seasonal_periods)
    return model.fit()


def evaluate_forecast(model_fit, test: pd.Series, steps: int, model_name: str):
    forecast = model_fit.forecast(steps=steps)
    score = rmse(test.values[:steps], forecast.values[:steps])
    print(f"{model_name:25s} | RMSE: {score:.4f}")
    return forecast, score
