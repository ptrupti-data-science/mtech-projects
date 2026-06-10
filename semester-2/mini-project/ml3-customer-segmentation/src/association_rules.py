"""
Semester 2 | ML3 Mini Project — Association Rule Mining (Apriori)
Market basket analysis for product recommendations.
"""

import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder


def encode_transactions(transactions: list) -> pd.DataFrame:
    te = TransactionEncoder()
    te_array = te.fit_transform(transactions)
    return pd.DataFrame(te_array, columns=te.columns_)


def run_apriori(df_encoded: pd.DataFrame, min_support: float = 0.05):
    frequent_itemsets = apriori(df_encoded, min_support=min_support, use_colnames=True)
    frequent_itemsets["length"] = frequent_itemsets["itemsets"].apply(len)
    print(f"Frequent itemsets found: {len(frequent_itemsets)}")
    return frequent_itemsets


def get_rules(frequent_itemsets: pd.DataFrame, metric: str = "confidence", min_threshold: float = 0.5):
    rules = association_rules(frequent_itemsets, metric=metric, min_threshold=min_threshold)
    rules = rules.sort_values("lift", ascending=False)
    print(f"Rules generated: {len(rules)}")
    print(rules[["antecedents", "consequents", "support", "confidence", "lift"]].head(10))
    return rules
