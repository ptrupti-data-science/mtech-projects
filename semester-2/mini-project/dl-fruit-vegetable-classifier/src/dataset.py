"""
Semester 2 | DL Mini Project — Fruit & Vegetable Classifier
Data loading with augmentation using ImageDataGenerator.
"""

from tensorflow.keras.preprocessing.image import ImageDataGenerator

IMG_SIZE   = (224, 224)
BATCH_SIZE = 32


def get_generators(train_dir: str, val_dir: str, test_dir: str = None):
    train_gen = ImageDataGenerator(
        rescale=1.0 / 255,
        rotation_range=20,
        width_shift_range=0.1,
        height_shift_range=0.1,
        horizontal_flip=True,
        zoom_range=0.2,
        shear_range=0.1,
    )
    val_gen  = ImageDataGenerator(rescale=1.0 / 255)
    test_gen = ImageDataGenerator(rescale=1.0 / 255)

    train_data = train_gen.flow_from_directory(
        train_dir, target_size=IMG_SIZE, batch_size=BATCH_SIZE,
        class_mode="categorical", seed=42
    )
    val_data = val_gen.flow_from_directory(
        val_dir, target_size=IMG_SIZE, batch_size=BATCH_SIZE,
        class_mode="categorical", shuffle=False
    )
    test_data = None
    if test_dir:
        test_data = test_gen.flow_from_directory(
            test_dir, target_size=IMG_SIZE, batch_size=BATCH_SIZE,
            class_mode="categorical", shuffle=False
        )

    print(f"Classes: {list(train_data.class_indices.keys())}")
    print(f"Train samples: {train_data.samples} | Val samples: {val_data.samples}")
    return train_data, val_data, test_data
