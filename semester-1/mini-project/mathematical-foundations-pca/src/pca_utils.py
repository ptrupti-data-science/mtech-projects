"""
Semester 1 | Maths Foundations Mini Project
PCA utilities — dimensionality reduction and visualisation.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA


def load_and_scale(filepath: str) -> tuple:
    df = pd.read_csv(filepath)
    # Drop non-numeric columns if any
    X = df.select_dtypes(include=[np.number])
    print(f"Loaded: {X.shape[0]} samples, {X.shape[1]} features")
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    return X_scaled, X.columns.tolist(), scaler


def run_pca(X_scaled: np.ndarray, n_components: int = None):
    pca = PCA(n_components=n_components)
    X_pca = pca.fit_transform(X_scaled)
    print(f"Components: {pca.n_components_} | Variance explained: {pca.explained_variance_ratio_.sum():.2%}")
    return pca, X_pca


def find_components_for_variance(X_scaled: np.ndarray, target_variance: float = 0.95) -> int:
    pca_full = PCA().fit(X_scaled)
    cumvar = np.cumsum(pca_full.explained_variance_ratio_)
    n_components = np.argmax(cumvar >= target_variance) + 1
    print(f"Components needed for {target_variance:.0%} variance: {n_components}")
    return n_components


def plot_scree(pca: PCA, top_n: int = 30):
    explained = pca.explained_variance_ratio_[:top_n]
    cumulative = np.cumsum(pca.explained_variance_ratio_)[:top_n]

    fig, axes = plt.subplots(1, 2, figsize=(13, 4))
    axes[0].bar(range(1, len(explained)+1), explained, color="steelblue", edgecolor="white")
    axes[0].set_title("Scree Plot — Individual Variance Explained")
    axes[0].set_xlabel("Principal Component")
    axes[0].set_ylabel("Variance Ratio")

    axes[1].plot(range(1, len(cumulative)+1), cumulative, marker="o", color="coral")
    axes[1].axhline(0.95, color="gray", linestyle="--", label="95% threshold")
    axes[1].set_title("Cumulative Variance Explained")
    axes[1].set_xlabel("Number of Components")
    axes[1].set_ylabel("Cumulative Variance")
    axes[1].legend()

    plt.tight_layout()
    plt.show()


def plot_2d_projection(X_pca: np.ndarray, labels=None, title: str = "PCA 2D Projection"):
    fig, ax = plt.subplots(figsize=(9, 6))
    if labels is not None:
        scatter = ax.scatter(X_pca[:, 0], X_pca[:, 1], c=labels,
                             cmap="Set1", alpha=0.6, edgecolors="k", s=20)
        plt.colorbar(scatter, ax=ax, label="Class")
    else:
        ax.scatter(X_pca[:, 0], X_pca[:, 1], alpha=0.5, edgecolors="k", s=20, color="steelblue")
    ax.set_title(title, fontsize=14, fontweight="bold")
    ax.set_xlabel("PC1")
    ax.set_ylabel("PC2")
    plt.tight_layout()
    plt.show()
