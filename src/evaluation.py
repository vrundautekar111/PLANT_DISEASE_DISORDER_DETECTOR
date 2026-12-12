
import json
import matplotlib.pyplot as plt
import numpy as np

from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

from config import REPORT_DIR, MODEL_PATH, CLASS_NAMES_PATH
from src.dataset_loader import load_datasets
import tensorflow as tf


def evaluate_model():

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    _, _, test_ds, class_names = load_datasets()

    model = tf.keras.models.load_model(MODEL_PATH)

    y_true = np.concatenate([
        labels.numpy() for _, labels in test_ds
    ])

    probabilities = model.predict(test_ds)
    y_pred = np.argmax(probabilities, axis=1)

    report = classification_report(
        y_true,
        y_pred,
        target_names=class_names,
        zero_division=0
    )

    print(report)

    (REPORT_DIR / "classification_report.txt").write_text(
        report,
        encoding="utf-8"
    )

    matrix = confusion_matrix(y_true, y_pred)

    display = ConfusionMatrixDisplay(
        confusion_matrix=matrix,
        display_labels=class_names
    )

    fig, ax = plt.subplots(figsize=(14, 12))

    display.plot(
        ax=ax,
        xticks_rotation=90,
        colorbar=False
    )

    plt.tight_layout()

    plt.savefig(
        REPORT_DIR / "confusion_matrix.png",
        dpi=200
    )

    plt.close(fig)


if __name__ == "__main__":
    evaluate_model()
