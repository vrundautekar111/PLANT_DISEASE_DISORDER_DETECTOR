
import json
import tensorflow as tf

from config import MODEL_DIR, MODEL_PATH, CLASS_NAMES_PATH, EPOCHS
from src.dataset_loader import load_datasets
from src.data_preprocessing import build_augmentation


def build_model(number_of_classes):

    base_model = tf.keras.applications.MobileNetV2(
        input_shape=(224, 224, 3),
        include_top=False,
        weights="imagenet"
    )

    base_model.trainable = False

    inputs = tf.keras.Input(shape=(224, 224, 3))

    x = build_augmentation()(inputs)
    x = base_model(x, training=False)
    x = tf.keras.layers.GlobalAveragePooling2D()(x)

    x = tf.keras.layers.Dropout(0.30)(x)

    outputs = tf.keras.layers.Dense(
        number_of_classes,
        activation="softmax"
    )(x)

    model = tf.keras.Model(inputs, outputs)

    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"]
    )

    return model, base_model


def train():

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    train_ds, val_ds, test_ds, class_names = load_datasets()

    print("Classes:", class_names)

    model, base_model = build_model(len(class_names))

    callbacks = [
        tf.keras.callbacks.EarlyStopping(
            monitor="val_loss",
            patience=4,
            restore_best_weights=True
        ),
        tf.keras.callbacks.ModelCheckpoint(
            filepath=str(MODEL_PATH),
            monitor="val_accuracy",
            save_best_only=True
        ),
        tf.keras.callbacks.ReduceLROnPlateau(
            monitor="val_loss",
            factor=0.3,
            patience=2
        )
    ]

    print("\nStarting initial training...")

    history = model.fit(
        train_ds,
        validation_data=val_ds,
        epochs=EPOCHS,
        callbacks=callbacks
    )

    # Fine-tune a small portion of MobileNetV2.
    base_model.trainable = True

    for layer in base_model.layers[:-30]:
        layer.trainable = False

    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=0.00001),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"]
    )

    print("\nStarting fine-tuning...")

    fine_history = model.fit(
        train_ds,
        validation_data=val_ds,
        epochs=5,
        callbacks=callbacks
    )

    best_model = tf.keras.models.load_model(MODEL_PATH)

    test_loss, test_accuracy = best_model.evaluate(test_ds)

    with open(CLASS_NAMES_PATH, "w", encoding="utf-8") as file:
        json.dump(class_names, file, indent=4)

    training_history = {
        "initial": history.history,
        "fine_tuning": fine_history.history,
        "test_accuracy": float(test_accuracy),
        "test_loss": float(test_loss)
    }

    with open(
        MODEL_DIR / "training_history.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(training_history, file, indent=4)

    print("\nTraining completed!")
    print("Test accuracy:", round(test_accuracy * 100, 2), "%")
    print("Model saved:", MODEL_PATH)


if __name__ == "__main__":
    train()
