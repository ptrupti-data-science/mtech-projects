"""
Semester 2 | DL Hackathon — Fake vs Real Image Classification
Dataset loading with augmentation.
"""

from tensorflow.keras.preprocessing.image import ImageDataGenerator


IMG_SIZE   = (128, 128)
BATCH_SIZE = 32


def get_generators(train_dir: str, test_dir: str):
    train_gen = ImageDataGenerator(
        rescale=1.0 / 255,
        rotation_range=20,
        width_shift_range=0.1,
        height_shift_range=0.1,
        horizontal_flip=True,
        zoom_range=0.15,
        validation_split=0.2,
    )
    test_gen = ImageDataGenerator(rescale=1.0 / 255)

    train_data = train_gen.flow_from_directory(
        train_dir, target_size=IMG_SIZE, batch_size=BATCH_SIZE,
        class_mode="binary", subset="training", seed=42
    )
    val_data = train_gen.flow_from_directory(
        train_dir, target_size=IMG_SIZE, batch_size=BATCH_SIZE,
        class_mode="binary", subset="validation", seed=42
    )
    test_data = test_gen.flow_from_directory(
        test_dir, target_size=IMG_SIZE, batch_size=BATCH_SIZE,
        class_mode=None, shuffle=False
    )

    return train_data, val_data, test_data
