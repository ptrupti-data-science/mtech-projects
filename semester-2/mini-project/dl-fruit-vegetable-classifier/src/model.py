"""
Semester 2 | DL Mini Project — Fruit & Vegetable Classifier
Model builder: simple CNN and MobileNetV2 transfer learning.
"""

import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.applications import MobileNetV2


def build_simple_cnn(num_classes: int, input_shape=(224, 224, 3)):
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
        layers.Dense(num_classes, activation="softmax"),
    ], name="SimpleCNN")
    return model


def build_mobilenetv2(num_classes: int, input_shape=(224, 224, 3), fine_tune_from: int = 100):
    """
    MobileNetV2 with ImageNet weights.
    fine_tune_from: layer index from which to unfreeze for fine-tuning.
    """
    base = MobileNetV2(weights="imagenet", include_top=False, input_shape=input_shape)

    # Phase 1: freeze entire base
    base.trainable = False

    inputs = tf.keras.Input(shape=input_shape)
    x = base(inputs, training=False)
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.Dense(256, activation="relu")(x)
    x = layers.Dropout(0.4)(x)
    outputs = layers.Dense(num_classes, activation="softmax")(x)

    model = tf.keras.Model(inputs, outputs, name="MobileNetV2_Transfer")
    return model, base


def unfreeze_for_finetuning(model, base_model, fine_tune_from: int = 100):
    """Unfreeze top layers of base model for fine-tuning."""
    base_model.trainable = True
    for layer in base_model.layers[:fine_tune_from]:
        layer.trainable = False
    print(f"Trainable layers: {sum(1 for l in model.layers if l.trainable)}")
    return model
