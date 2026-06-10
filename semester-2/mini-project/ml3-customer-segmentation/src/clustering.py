"""
Semester 2 | ML3 Mini Project — Customer Segmentation
K-Means, Hierarchical Clustering, and evaluation utilities.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score
from scipy.cluster.hierarchy import dendrogram, linkage


def scale_features(df: pd.DataFrame, cols: list) -> np.ndarray:
    scaler = StandardScaler()
    return scaler.fit_transform(df[cols]), scaler


def elbow_and_silhouette(X: np.ndarray, k_range=range(2, 11)):
    inertias, silhouettes = [], []
    for k in k_range:
        km = KMeans(n_clusters=k, random_state=42, n_init=10)
        labels = km.fit_predict(X)
        inertias.append(km.inertia_)
        silhouettes.append(silhouette_score(X, labels))

    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    axes[0].plot(list(k_range), inertias, marker="o", color="steelblue")
    axes[0].set_title("Elbow Method"); axes[0].set_xlabel("K"); axes[0].set_ylabel("Inertia")

    axes[1].plot(list(k_range), silhouettes, marker="o", color="coral")
    axes[1].set_title("Silhouette Score"); axes[1].set_xlabel("K"); axes[1].set_ylabel("Score")

    plt.tight_layout(); plt.show()
    best_k = list(k_range)[np.argmax(silhouettes)]
    print(f"Best K by silhouette: {best_k}")
    return best_k


def fit_kmeans(X: np.ndarray, k: int) -> np.ndarray:
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    return km.fit_predict(X)


def plot_dendrogram(X: np.ndarray, max_d: int = 50, save_path: str = None):
    Z = linkage(X, method="ward")
    fig, ax = plt.subplots(figsize=(14, 5))
    dendrogram(Z, truncate_mode="lastp", p=max_d, ax=ax)
    ax.set_title("Hierarchical Clustering Dendrogram", fontsize=13, fontweight="bold")
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150)
    plt.show()


def profile_clusters(df: pd.DataFrame, cluster_col: str, feature_cols: list):
    profile = df.groupby(cluster_col)[feature_cols].mean().round(2)
    print(profile)
    fig, ax = plt.subplots(figsize=(10, 5))
    profile.T.plot(kind="bar", ax=ax, colormap="Set2", edgecolor="white")
    ax.set_title("Cluster Profiles", fontsize=13, fontweight="bold")
    ax.set_ylabel("Mean Value")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout(); plt.show()
    return profile
