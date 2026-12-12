
import json
import numpy as np
import tensorflow as tf

from PIL import Image

from config import MODEL_PATH, CLASS_NAMES_PATH
from src.data_preprocessing import preprocess_image


class PlantDiseasePredictor:

    def __init__(self):

        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                "Trained model not found. Run python train.py first."
            )

        if not CLASS_NAMES_PATH.exists():
            raise FileNotFoundError("Class names file not found.")

        self.model = tf.keras.models.load_model(MODEL_PATH)

        with open(CLASS_NAMES_PATH, "r", encoding="utf-8") as file:
            self.class_names = json.load(file)

    def predict(self, image):

        if not isinstance(image, Image.Image):
            raise TypeError("Input must be a PIL image.")

        processed = preprocess_image(image)

        probabilities = self.model.predict(
            processed,
            verbose=0
        )[0]

        if len(probabilities) != len(self.class_names):
            raise ValueError("Model output and class names do not match.")

        index = int(np.argmax(probabilities))

        top_indices = np.argsort(probabilities)[::-1][:3]

        return {
            "disease": self.class_names[index],
            "confidence": float(probabilities[index]),
            "top_predictions": [
                {
                    "class": self.class_names[i],
                    "confidence": float(probabilities[i])
                }
                for i in top_indices
            ]
        }
