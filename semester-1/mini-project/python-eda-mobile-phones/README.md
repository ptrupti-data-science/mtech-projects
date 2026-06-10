# Semester 1 | Mini Project | Python (PDS) — Mobile Phones EDA

![Semester](https://img.shields.io/badge/Semester-1-blue)
![Type](https://img.shields.io/badge/Type-Mini%20Project-green)
![Subject](https://img.shields.io/badge/Subject-Python%20for%20Data%20Science-orange)

## Problem Statement

Perform exploratory data analysis on a dataset of 1,225 mobile phones available in the market. Uncover pricing patterns, brand dominance, OS distribution, screen size trends and popularity drivers using Python data science libraries.

## Key Findings

- Samsung leads with 168 listings; Android dominates at ~75% OS share
- Memory size is the strongest predictor of price
- Budget segment (< ₹3000) shows highest seller count per model
- Phone releases peaked in Oct 2020 — likely festive season effect
- Popularity does not always follow price; mid-range phones can outperform flagships in popularity

## Project Structure

```
python-eda-mobile-phones/
├── data/
│   └── phones_data.csv        # 1,225 mobile phone records
├── notebooks/
│   └── eda_mobile_phones.ipynb
├── src/
│   └── eda_utils.py           # Reusable plotting utilities
├── outputs/
│   └── figures/               # Saved plots
├── requirements.txt
└── README.md
```

## Setup

```bash
pip install -r requirements.txt
jupyter notebook notebooks/eda_mobile_phones.ipynb
```

## Dataset Features

`brand_name`, `os`, `popularity`, `best_price`, `lowest_price`, `highest_price`, `sellers_amount`, `screen_size`, `memory_size`, `battery_size`, `release_date`

## Tech Stack

- Python 3.10, Pandas, NumPy, Matplotlib, Seaborn, Jupyter
