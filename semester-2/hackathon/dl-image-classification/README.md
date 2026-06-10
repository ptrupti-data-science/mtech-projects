# Semester 2 | Hackathon | DL — Fake vs Real Image Classification

![Semester](https://img.shields.io/badge/Semester-2-blue)
![Type](https://img.shields.io/badge/Type-Hackathon-red)
![Subject](https://img.shields.io/badge/Subject-Deep%20Learning-orange)

## Problem Statement

Binary image classification — distinguish between real and AI-generated (fake) images. Evaluated on accuracy on a held-out test set.

## Approach

1. Data loading with `ImageDataGenerator` — augmentation on training set
2. Baseline CNN built from scratch
3. Transfer learning with **EfficientNetB0** (ImageNet weights, fine-tuned last layers)
4. EfficientNetB0 selected as final model — achieved high validation accuracy

## Project Structure

```
dl-image-classification/
├── data/
│   ├── train/
│   │   ├── real/
│   │   └── fake/
│   └── test/
├── notebooks/
│   └── fake_real_image_classifier.ipynb
├── src/
│   ├── dataset.py
│   └── model.py
├── submissions/
│   └── submission.csv
├── requirements.txt
└── README.md
```

## Setup

```bash
pip install -r requirements.txt
jupyter notebook notebooks/fake_real_image_classifier.ipynb
```

## Results

| Model | Val Accuracy |
|---|---|
| CNN from scratch | ~85% |
| EfficientNetB0 (fine-tuned) | ~97% |

## Tech Stack

- Python 3.10, TensorFlow/Keras, EfficientNet
- NumPy, Matplotlib, Pandas
