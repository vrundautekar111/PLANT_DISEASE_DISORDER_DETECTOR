
from pathlib import Path
import tensorflow as tf

from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

from config import (
    TRAIN_DIR,
    VALIDATION_DIR,
    TEST_DIR,
    IMAGE_SIZE,
    BATCH_SIZE,
    RANDOM_SEED
)

AUTOTUNE = tf.data.AUTOTUNE


def get_class_names(directory):
    """Return sorted class folder names."""
    directory = Path(directory)

    if not directory.exists():
        raise FileNotFoundError(
            f"Dataset folder does not exist: {directory}"
        )

    classes = sorted([
        folder.name
        for folder in directory.iterdir()
        if folder.is_dir()
    ])

    if not classes:
        raise ValueError(
            f"No class folders found inside: {directory}"
        )

    return classes


def load_split(directory, class_names, shuffle):
    """Load one dataset split using consistent class labels."""
    directory = Path(directory)

    dataset = tf.keras.utils.image_dataset_from_directory(
        directory,
        labels="inferred",
        label_mode="int",
        class_names=class_names,
        image_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        shuffle=shuffle,
        seed=RANDOM_SEED
    )

    # Prepare images for MobileNetV2.
    dataset = dataset.map(
        lambda images, labels: (
            preprocess_input(tf.cast(images, tf.float32)),
            labels
        ),
        num_parallel_calls=AUTOTUNE
    )

    return dataset.prefetch(AUTOTUNE)


def load_datasets():
    """
    Load training, validation and test datasets.

    Returns:
        train_ds, validation_ds, test_ds, class_names
    """

    train_classes = get_class_names(TRAIN_DIR)
    validation_classes = get_class_names(VALIDATION_DIR)
    test_classes = get_class_names(TEST_DIR)

    # All three folders must contain identical class folders.
    if not (
        train_classes == validation_classes == test_classes
    ):
        raise ValueError(
            "Class folders do not match between train, "
            "validation and test directories.\n"
            f"Train: {train_classes}\n"
            f"Validation: {validation_classes}\n"
            f"Test: {test_classes}"
        )

    class_names = train_classes

    print("\nDataset classes:")
    for index, class_name in enumerate(class_names):
        print(f"{index}: {class_name}")

    print(f"\nTotal classes: {len(class_names)}")

    train_ds = load_split(
        TRAIN_DIR,
        class_names,
        shuffle=True
    )

    validation_ds = load_split(
        VALIDATION_DIR,
        class_names,
        shuffle=False
    )

    test_ds = load_split(
        TEST_DIR,
        class_names,
        shuffle=False
    )

    print("\nAll datasets loaded successfully!")

    return train_ds, validation_ds, test_ds, class_names

