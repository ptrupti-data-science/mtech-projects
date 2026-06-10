# Semester 1 | Hackathon | ML1 — Rental Price Prediction

![Semester](https://img.shields.io/badge/Semester-1-blue)
![Type](https://img.shields.io/badge/Type-Hackathon-red)
![Subject](https://img.shields.io/badge/Subject-Machine%20Learning%201-orange)

## Problem Statement

Predict rental prices of properties using structured tabular data. The hackathon required merging auxiliary datasets (average rent by location, distance from city centre) and building a regression model to minimise RMSE on the test set.

## Approach

1. Merged 3 datasets — train, average rent, distance from city centre
2. Handled missing values and engineered features (log transforms, interaction terms)
3. Validated OLS assumptions — linearity, homoscedasticity, normality of residuals
4. Compared Linear Regression, Ridge (α=10), and Lasso (α=0.1)
5. Ridge regression selected as final model based on cross-validated RMSE

## Project Structure

```
ml1-rental-price-prediction/
├── data/
│   ├── train.csv
│   ├── test.csv
│   ├── avg_rent.csv
│   ├── dist_from_city_centre.csv
│   └── sample_submission.csv
├── notebooks/
│   └── rental_price_prediction.ipynb
├── src/
│   ├── preprocess.py
│   └── train.py
├── submissions/
│   └── submission.csv
├── requirements.txt
└── README.md
```

## Setup

```bash
pip install -r requirements.txt
python src/train.py
```

## Results

| Model | CV RMSE |
|---|---|
| Linear Regression | baseline |
| Ridge (α=10) | best |
| Lasso (α=0.1) | similar to Ridge |

## Tech Stack

- Python 3.10, scikit-learn, Statsmodels, Pandas, Seaborn
