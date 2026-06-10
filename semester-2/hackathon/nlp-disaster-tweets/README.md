# Semester 2 | Hackathon | NLP — Disaster Tweet Classification

![Semester](https://img.shields.io/badge/Semester-2-blue)
![Type](https://img.shields.io/badge/Type-Hackathon-red)
![Subject](https://img.shields.io/badge/Subject-Natural%20Language%20Processing-orange)

## Problem Statement

Binary text classification: predict whether a tweet is about a real disaster or not. Evaluated on F1-score on a held-out test set.

## Approach

1. Text cleaning — remove URLs, mentions, hashtags, punctuation, stopwords
2. Feature extraction — TF-IDF (unigram + bigram), Word2Vec embeddings
3. Models compared — Naive Bayes, Logistic Regression, LinearSVC
4. LinearSVC with TF-IDF selected as final submission

## Project Structure

```
nlp-disaster-tweets/
├── data/
│   ├── train.csv
│   ├── test.csv
│   └── sample_submission.csv
├── notebooks/
│   └── disaster_tweet_classification.ipynb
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
python -c "import nltk; nltk.download('stopwords')"
python src/train.py
```

## Results

| Model | F1-Score |
|---|---|
| Naive Bayes + TF-IDF | ~0.79 |
| Logistic Regression  | ~0.81 |
| LinearSVC + TF-IDF   | ~0.82 |

## Tech Stack

- Python 3.10, scikit-learn, NLTK, Pandas
