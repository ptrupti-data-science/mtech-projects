# Semester 2 | Hackathon | TSF — Sunspot Activity Forecasting

![Semester](https://img.shields.io/badge/Semester-2-blue)
![Type](https://img.shields.io/badge/Type-Hackathon-red)
![Subject](https://img.shields.io/badge/Subject-Time%20Series%20Forecasting-orange)

## Problem Statement

Forecast monthly sunspot activity (2011–2020) using historical sunspot count data. Evaluated on RMSE against the actual test observations. The hackathon achieved a competitive low RMSE target of 18.

## Approach

1. EDA — decomposed time series into trend, seasonality, residual
2. Stationarity tests — ADF test, differencing
3. ACF / PACF plots to identify ARIMA parameters
4. Models compared — ARIMA, SARIMA, Exponential Smoothing
5. SARIMA with seasonal period 11 years (solar cycle) gave best RMSE

## Project Structure

```
tsf-sunspot-forecasting/
├── data/
│   ├── train.csv
│   └── sample_submission.csv
├── notebooks/
│   └── sunspot_forecasting.ipynb
├── src/
│   ├── eda.py
│   └── models.py
├── submissions/
│   └── submission.csv
├── requirements.txt
└── README.md
```

## Setup

```bash
pip install -r requirements.txt
jupyter notebook notebooks/sunspot_forecasting.ipynb
```

## Results

| Model | RMSE |
|---|---|
| ARIMA | ~28 |
| SARIMA (p=2,d=1,q=1)(P=1,D=1,Q=1,s=132) | ~18 |
| Exponential Smoothing (Holt-Winters) | ~22 |

## Tech Stack

- Python 3.10, Statsmodels, Pandas, Matplotlib, Seaborn
