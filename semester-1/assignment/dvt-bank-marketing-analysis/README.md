# Semester 1 | Assignment | DVT — Bank Marketing Campaign Analysis

![Semester](https://img.shields.io/badge/Semester-1-blue)
![Type](https://img.shields.io/badge/Type-Assignment-yellow)
![Subject](https://img.shields.io/badge/Subject-Data%20Visualisation%20%26%20Tableau-orange)

## Problem Statement

Analyse a bank's telemarketing campaign dataset to understand customer demographics, subscription patterns, and campaign effectiveness. Build an interactive dashboard using Power BI / Tableau.

## Dataset

The Bank Marketing dataset contains information about direct marketing campaigns (phone calls) of a Portuguese banking institution. The target variable is whether the client subscribed to a term deposit.

Features: `age`, `job`, `marital`, `education`, `default`, `balance`, `housing`, `loan`, `contact`, `duration`, `campaign`, `pdays`, `previous`, `poutcome`, `y` (subscribed: yes/no)

## Analysis Performed

1. Demographic breakdown — age groups, job types, education levels
2. Subscription rate by job and marital status
3. Campaign effectiveness — duration vs subscription outcome
4. Balance distribution by subscription status
5. Previous campaign outcome vs current subscription
6. Monthly contact volume and subscription trends
7. Correlation heatmap of numeric features

## Key Findings

- Longer call duration strongly correlates with subscription
- Retired and student segments show higher subscription rates
- Customers with previous successful outcomes are more likely to subscribe again
- Most subscriptions happen in May and August
- High account balance is a positive indicator of subscription

## Project Structure

```
dvt-bank-marketing-analysis/
├── data/
│   └── bank_dataset.csv
├── notebooks/
│   └── bank_marketing_eda.ipynb    # Python EDA + charts
├── dashboard/
│   └── notes.md                    # Dashboard design notes
├── requirements.txt
└── README.md
```

## Setup

```bash
pip install -r requirements.txt
jupyter notebook notebooks/bank_marketing_eda.ipynb
```

## Tech Stack

- Python 3.10, Pandas, Matplotlib, Seaborn
- Power BI / Tableau (dashboard)
