
import random
import shutil
import argparse
from pathlib import Path

# Project folders
PROJECT_DIR = Path(__file__).resolve().parent

SOURCE_DIR = PROJECT_DIR / "dataset" / "raw" / "PlantVillage"
OUTPUT_DIR = PROJECT_DIR / "dataset"

# Dataset split ratios
TRAIN_RATIO = 0.70
VALIDATION_RATIO = 0.15
TEST_RATIO = 0.15

RANDOM_SEED = 42

IMAGE_EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".bmp", ".webp"
}


def get_class_folders(source_dir):
    """Find folders containing class images."""
    folders = [
        folder for folder in source_dir.iterdir()
        if folder.is_dir()
        and any(
            file.suffix.lower() in IMAGE_EXTENSIONS
            for file in folder.rglob("*")
            if file.is_file()
        )
    ]

    return sorted(folders)


def split_images(images):
    """Split images into train, validation and test."""
    random.shuffle(images)

    total = len(images)

    train_count = int(total * TRAIN_RATIO)
    validation_count = int(total * VALIDATION_RATIO)

    train_images = images[:train_count]
    validation_images = images[
        train_count:train_count + validation_count
    ]
    test_images = images[train_count + validation_count:]

    return train_images, validation_images, test_images


def main(overwrite=False):
    if not SOURCE_DIR.exists():
        raise FileNotFoundError(
            f"Dataset not found: {SOURCE_DIR}\n"
            "Extract the Kaggle dataset into dataset/raw/PlantVillage."
        )

    class_folders = get_class_folders(SOURCE_DIR)

    if not class_folders:
        raise ValueError(
            "No class folders containing images were found."
        )

    output_folders = [
        OUTPUT_DIR / "train",
        OUTPUT_DIR / "validation",
        OUTPUT_DIR / "test"
    ]

    if any(folder.exists() and any(folder.iterdir())
           for folder in output_folders):

        if not overwrite:
            raise FileExistsError(
                "Training folders already contain data.\n"
                "Use --overwrite to rebuild the split."
            )

        for folder in output_folders:
            if folder.exists():
                shutil.rmtree(folder)

    for folder in output_folders:
        folder.mkdir(parents=True, exist_ok=True)

    random.seed(RANDOM_SEED)

    print("\nStarting dataset splitting...\n")

    total_images = 0

    for class_folder in class_folders:

        class_name = class_folder.name

        images = [
            file for file in class_folder.rglob("*")
            if file.is_file()
            and file.suffix.lower() in IMAGE_EXTENSIONS
        ]

        if len(images) < 3:
            print(
                f"Skipping {class_name}: "
                f"only {len(images)} images found."
            )
            continue

        train, validation, test = split_images(images)

        split_data = {
            "train": train,
            "validation": validation,
            "test": test
        }

        for split_name, split_images_list in split_data.items():

            destination = OUTPUT_DIR / split_name / class_name
            destination.mkdir(parents=True, exist_ok=True)

            for image_path in split_images_list:
                shutil.copy2(
                    image_path,
                    destination / image_path.name
                )

        total_images += len(images)

        print(
            f"{class_name}: "
            f"Train={len(train)}, "
            f"Validation={len(validation)}, "
            f"Test={len(test)}"
        )

    print("\nDataset splitting completed!")
    print(f"Total images processed: {total_images}")

    for split_name in ["train", "validation", "test"]:
        folder = OUTPUT_DIR / split_name
        count = sum(
            1 for file in folder.rglob("*")
            if file.is_file()
            and file.suffix.lower() in IMAGE_EXTENSIONS
        )
        print(f"{split_name}: {count} images")

    print("\nDataset is ready for model training.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Delete and recreate existing split folders."
    )

    args = parser.parse_args()
    main(overwrite=args.overwrite)
