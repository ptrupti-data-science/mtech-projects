"""
Semester 2 | NLP Hackathon — Disaster Tweet Classification
Text cleaning and TF-IDF vectorization.
"""

import re
import nltk
import pandas as pd
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer

nltk.download("stopwords", quiet=True)
STOP_WORDS = set(stopwords.words("english"))


def clean_tweet(text: str) -> str:
    text = str(text).lower()
    text = re.sub(r"http\S+|www\S+", " ", text)       # remove URLs
    text = re.sub(r"@\w+", " ", text)                  # remove mentions
    text = re.sub(r"#(\w+)", r"\1 ", text)             # remove hashtag symbol
    text = re.sub(r"[^a-z\s]", " ", text)              # keep letters only
    text = re.sub(r"\s+", " ", text).strip()
    tokens = [w for w in text.split() if w not in STOP_WORDS and len(w) > 2]
    return " ".join(tokens)


def load_data(train_path: str, test_path: str):
    train = pd.read_csv(train_path)
    test  = pd.read_csv(test_path)
    train["clean_text"] = train["text"].apply(clean_tweet)
    test["clean_text"]  = test["text"].apply(clean_tweet)
    print(f"Train: {train.shape} | Test: {test.shape}")
    return train, test


def build_vectorizer():
    return TfidfVectorizer(max_features=15000, ngram_range=(1, 2), sublinear_tf=True)
