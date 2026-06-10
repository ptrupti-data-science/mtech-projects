# Semester 2 | Mini Project | ML3 — Customer Segmentation & Recommendations

![Semester](https://img.shields.io/badge/Semester-2-blue)
![Type](https://img.shields.io/badge/Type-Mini%20Project-green)
![Subject](https://img.shields.io/badge/Subject-Machine%20Learning%203%20(Unsupervised)-orange)

## Problem Statement

Segment customers based on purchasing behaviour and build a recommendation system using unsupervised learning techniques. The dataset contains health/retail customer transaction data.

## Approach

1. EDA — purchase patterns, frequency analysis, RFM (Recency, Frequency, Monetary) features
2. K-Means clustering — elbow method and silhouette score to find optimal k
3. Hierarchical clustering — dendrogram analysis
4. Cluster profiling — understand each segment's characteristics
5. Association Rule Mining (Apriori) — market basket analysis for recommendations

## Project Structure

```
ml3-customer-segmentation/
├── data/
│   └── ML3_data.csv
├── notebooks/
│   └── customer_segmentation.ipynb
├── src/
│   ├── preprocess.py
│   ├── clustering.py
│   └── association_rules.py
├── requirements.txt
└── README.md
```

## Setup

```bash
pip install -r requirements.txt
jupyter notebook notebooks/customer_segmentation.ipynb
```

## Key Results

- Optimal number of clusters: 4 (elbow + silhouette)
- Cluster 0 — High value, low frequency (Premium buyers)
- Cluster 1 — Low value, high frequency (Regular buyers)
- Cluster 2 — Dormant / at-risk customers
- Cluster 3 — New customers
- Top association rules extracted with min support=0.05, confidence=0.5

## Tech Stack

- Python 3.10, scikit-learn, mlxtend, Pandas, Matplotlib, Seaborn
