
import tensorflow as tf
import numpy as np
import cv2

from PIL import Image

from src.data_preprocessing import preprocess_image


def make_gradcam_heatmap(image, model, last_conv_layer_name):

    processed = preprocess_image(image)

    grad_model = tf.keras.models.Model(
        inputs=model.inputs,
        outputs=[
            model.get_layer(last_conv_layer_name).output,
            model.output
        ]
    )

    with tf.GradientTape() as tape:

        conv_outputs, predictions = grad_model(processed)

        class_index = tf.argmax(
            predictions[0]
        )

        loss = predictions[:, class_index]

    gradients = tape.gradient(
        loss,
        conv_outputs
    )

    weights = tf.reduce_mean(
        gradients,
        axis=(0, 1, 2)
    )

    heatmap = tf.reduce_sum(
        weights * conv_outputs[0],
        axis=-1
    )

    heatmap = tf.maximum(heatmap, 0)

    heatmap /= tf.reduce_max(heatmap) + 1e-8

    return heatmap.numpy()


def overlay_gradcam(image, heatmap):

    original = np.array(
        image.convert("RGB").resize((224, 224))
    )

    heatmap = cv2.resize(
        heatmap,
        (224, 224)
    )

    heatmap = np.uint8(255 * heatmap)

    heatmap = cv2.applyColorMap(
        heatmap,
        cv2.COLORMAP_JET
    )

    heatmap = cv2.cvtColor(
        heatmap,
        cv2.COLOR_BGR2RGB
    )

    overlay = cv2.addWeighted(
        original,
        0.6,
        heatmap,
        0.4,
        0
    )

    return Image.fromarray(overlay)
