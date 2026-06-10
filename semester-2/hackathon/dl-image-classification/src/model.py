"""
Semester 2 | DL Hackathon — Fake vs Real Image Classification
Model factory: simple CNN and EfficientNetB0 transfer learning.
"""

import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.applications import EfficientNetB0


def build_simple_cnn(input_shape=(128, 128, 3), num_classes=1):
    model = models.Sequential([
        layers.Conv2D(32, 3, activation="relu", padding="same", input_shape=input_shape),
        layers.BatchNormalization(),
        layers.MaxPooling2D(2),

        layers.Conv2D(64, 3, activation="relu", padding="same"),
        layers.BatchNormalization(),
        layers.MaxPooling2D(2),

        layers.Conv2D(128, 3, activation="relu", padding="same"),
        layers.BatchNormalization(),
        layers.MaxPooling2D(2),

        layers.GlobalAveragePooling2D(),
        layers.Dense(256, activation="relu"),
        layers.Dropout(0.4),
        layers.Dense(num_classes, activation="sigmoid"),
    ], name="SimpleCNN")
    return model


def build_efficientnet(input_shape=(128, 128, 3), num_classes=1, fine_tune_from: int = 200):
    base = EfficientNetB0(weights="imagenet", include_top=False, input_shape=input_shape)

    # Freeze base, then unfreeze top layers for fine-tuning
    base.trainable = True
    for layer in base.layers[:fine_tune_from]:
        layer.trainable = False

    inputs = tf.keras.Input(shape=input_shape)
    x = base(inputs, training=False)
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.Dense(256, activation="relu")(x)
    x = layers.Dropout(0.4)(x)
    outputs = layers.Dense(num_classes, activation="sigmoid")(x)

    return tf.keras.Model(inputs, outputs, name="EfficientNetB0_FT")
