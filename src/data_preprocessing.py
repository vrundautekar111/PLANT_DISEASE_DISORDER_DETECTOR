
import tensorflow as tf

from tensorflow.keras.applications.mobilenet_v2 import preprocess_input


IMAGE_SIZE = (224, 224)


def preprocess_image(image):
    """
    Preprocess a PIL image for MobileNetV2.
    """

    image = image.convert("RGB")

    image = image.resize(IMAGE_SIZE)

    image_array = tf.keras.utils.img_to_array(image)

    image_array = preprocess_input(image_array)

    return tf.expand_dims(image_array, axis=0)


def build_augmentation():
    return tf.keras.Sequential([
        tf.keras.layers.RandomFlip("horizontal"),
        tf.keras.layers.RandomRotation(0.10),
        tf.keras.layers.RandomZoom(0.10),
        tf.keras.layers.RandomContrast(0.10)
    ], name="image_augmentation")
