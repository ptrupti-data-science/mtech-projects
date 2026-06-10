# Semester 1 | Mini Project | Statistics (SMDM) — Garment Worker Productivity

![Semester](https://img.shields.io/badge/Semester-1-blue)
![Type](https://img.shields.io/badge/Type-Mini%20Project-green)
![Subject](https://img.shields.io/badge/Subject-Statistics%20%26%20Data%20Modelling-orange)

## Problem Statement

Statistical analysis of garment factory worker productivity (UCI ML Repository, 2015). The objective is to identify factors affecting actual productivity through descriptive statistics, hypothesis testing, and ANOVA.

## Analysis Performed

| # | Analysis | Method |
|---|---|---|
| 1 | Summary statistics by quarter and department | Descriptive Stats |
| 2 | Productivity distribution by dept / quarter | Histogram, Box Plot |
| 3 | Finishing dept productivity > 0.75? | One-sample Z-test |
| 4 | Sewing dept productivity > 0.75? | One-sample Z-test |
| 5 | Finishing vs Sewing productivity | Two-sample t-test |
| 6 | Finishing vs Sewing incentive comparison | Two-sample t-test |
| 7 | Productivity class distribution in sewing | Chi-square goodness of fit |
| 8 | Quarter impact on productivity | One-way ANOVA |
| 9 | Day + Quarter combined impact | Two-way ANOVA |
| 10 | Correlation — all variables | Heatmap |

## Key Conclusions

- Finishing dept significantly exceeds 0.75 productivity target (Z-test, p < 0.05)
- Quarter has a statistically significant impact on productivity (ANOVA, p < 0.05)
- Manager's assumed 30/40/30 class distribution is rejected by chi-square
- Incentives are not strongly correlated with actual productivity

## Project Structure

```
statistics-garment-productivity/
├── data/
│   └── garments_worker_productivity.csv
├── notebooks/
│   └── productivity_analysis.ipynb
├── src/
│   └── stats_utils.py
├── requirements.txt
└── README.md
```

## Setup

```bash
pip install -r requirements.txt
jupyter notebook notebooks/productivity_analysis.ipynb
```

## Dataset

Source: [UCI ML Repository](https://archive.ics.uci.edu/ml/datasets/productivity+prediction+of+garment+employees)

## Tech Stack

- Python 3.10, SciPy, Statsmodels, Pandas, Seaborn
