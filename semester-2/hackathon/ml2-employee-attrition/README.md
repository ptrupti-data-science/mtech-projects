# Semester 2 | Hackathon | ML2 — Employee Attrition Classification

![Semester](https://img.shields.io/badge/Semester-2-blue)
![Type](https://img.shields.io/badge/Type-Hackathon-red)
![Subject](https://img.shields.io/badge/Subject-Machine%20Learning%202-orange)

## Problem Statement

Predict whether an employee will leave the organisation (attrition) based on HR features. Binary classification with imbalanced classes — the hackathon evaluated AUC-ROC on a held-out test set.

## Approach

1. EDA — attrition rate analysis by department, job role, overtime, satisfaction levels
2. Preprocessing — label encoding, standard scaling, handling class imbalance with SMOTE
3. Models compared — Logistic Regression, Random Forest, Gradient Boosting
4. Hyperparameter tuning with GridSearchCV on best model
5. Threshold tuning to optimise F1 score for the minority class

## Project Structure

```
ml2-employee-attrition/
├── data/
│   ├── Train_Dataset.csv
│   ├── Test_Dataset.csv
│   ├── Data_Dictionary.csv
│   └── Sample_Submission.csv
├── notebooks/
│   └── employee_attrition.ipynb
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

| Model | AUC-ROC | F1 (Attrition) |
|---|---|---|
| Logistic Regression | ~0.80 | ~0.55 |
| Random Forest | ~0.86 | ~0.65 |
| Gradient Boosting | ~0.88 | ~0.68 |

## Tech Stack

- Python 3.10, scikit-learn, imbalanced-learn, XGBoost, Pandas, Seaborn
