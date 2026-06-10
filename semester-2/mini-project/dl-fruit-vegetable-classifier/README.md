# Semester 2 | Mini Project | Deep Learning — Fruit & Vegetable Classifier

![Semester](https://img.shields.io/badge/Semester-2-blue)
![Type](https://img.shields.io/badge/Type-Mini%20Project%20%2F%20Assessment-green)
![Subject](https://img.shields.io/badge/Subject-Deep%20Learning-orange)

## Overview

Multi-class image classification of fruits and vegetables using MobileNetV2 transfer learning. The model is trained on a labelled image dataset and achieves >97% validation accuracy after fine-tuning.

## Approach

1. Dataset loaded with `ImageDataGenerator` — augmentation on train set
2. Baseline: simple CNN trained from scratch
3. Transfer learning: **MobileNetV2** with ImageNet weights, head replaced with custom classifier
4. Fine-tuning: top layers of MobileNetV2 unfrozen and trained at low learning rate
5. Evaluation: per-class accuracy, confusion matrix, sample predictions

## Project Structure

```
dl-fruit-vegetable-classifier/
├── data/
│   ├── train/          # Subfolders per class
│   ├── validation/
│   └── test/
├── notebooks/
│   └── fruit_veg_classifier.ipynb
├── src/
│   ├── dataset.py      # Data loading and augmentation
│   └── model.py        # MobileNetV2 model builder
├── requirements.txt
└── README.md
```

## Setup

```bash
pip install -r requirements.txt
jupyter notebook notebooks/fruit_veg_classifier.ipynb
```

## Results

| Model | Val Accuracy |
|---|---|
| CNN from scratch | ~78% |
| MobileNetV2 (frozen base) | ~94% |
| MobileNetV2 (fine-tuned) | ~97% |

## Tech Stack

- Python 3.10, TensorFlow/Keras
- MobileNetV2, ImageDataGenerator
- NumPy, Matplotlib, Pandas
