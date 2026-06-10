# Semester 1 | Mini Project | Mathematical Foundations — PCA & Signal Processing

![Semester](https://img.shields.io/badge/Semester-1-blue)
![Type](https://img.shields.io/badge/Type-Mini%20Project-green)
![Subject](https://img.shields.io/badge/Subject-Mathematical%20Foundations%20of%20Data%20Science-orange)

## Overview

A two-part mini project applying mathematical concepts from linear algebra and signal processing to real datasets:

- **Part 1 — PCA on Lung Cancer Dataset**: Dimensionality reduction using Principal Component Analysis. Retain 95% variance while reducing features significantly.
- **Part 2 — Signal Processing (Audio)**: Apply Fourier Transform to decompose and analyse a `.wav` audio signal. Identify dominant frequencies and reconstruct the signal.

## Part 1: PCA — Lung Cancer Features

- Dataset: `Lung_feat.csv` (high-dimensional feature matrix)
- PCA applied to reduce to components explaining 95% variance
- Visualised explained variance (scree plot), cumulative variance, and 2D projection

## Part 2: Signal Processing

- Audio file: `my_voice.wav`
- Applied FFT (Fast Fourier Transform) to extract frequency spectrum
- Identified dominant frequency components
- Reconstructed filtered signal by removing noise

## Project Structure

```
mathematical-foundations-pca/
├── data/
│   ├── Lung_feat.csv
│   ├── Lung_feat_PCA_95.csv     # PCA-reduced dataset
│   └── my_voice.wav             # Audio signal
├── notebooks/
│   └── maths_foundations_project.ipynb
├── src/
│   ├── pca_utils.py
│   └── signal_utils.py
├── requirements.txt
└── README.md
```

## Setup

```bash
pip install -r requirements.txt
jupyter notebook notebooks/maths_foundations_project.ipynb
```

## Tech Stack

- Python 3.10, NumPy, SciPy
- scikit-learn (PCA)
- Matplotlib, Librosa (audio)
