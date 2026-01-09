import tensorflow as tf
import os
import numpy as np


def _representative_dataset_generator(num_samples=100):
    # Use MNIST test samples as representative dataset for post-training quantization
    (x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()
    x = x_test.reshape(-1, 28, 28, 1).astype("float32") / 255.0
    for i in range(min(num_samples, x.shape[0])):
        # Yield a batch-sized input (1,28,28,1)
        yield [np.expand_dims(x[i], axis=0)]


def quantize_model(model_path, output_path):
    converter = tf.lite.TFLiteConverter.from_saved_model(model_path)
    # Enable default optimizations (dynamic range quantization)
    converter.optimizations = [tf.lite.Optimize.DEFAULT]
    # Representative dataset for better quantization
    converter.representative_dataset = _representative_dataset_generator
    
    try:
        tflite_model = converter.convert()
    except Exception as e:
        print(f"Warning: Full INT8 conversion failed, falling back to dynamic range. Error: {e}")
        converter = tf.lite.TFLiteConverter.from_saved_model(model_path)
        converter.optimizations = [tf.lite.Optimize.DEFAULT]
        tflite_model = converter.convert()

    with open(output_path, "wb") as f:
        f.write(tflite_model)
    print(f"✓ Quantized model saved to {output_path} ({len(tflite_model) / 1024:.2f} KB)")


def generate_optimized_models(model_path):
    os.makedirs("models/optimized", exist_ok=True)

    outputs = {
        "INT8_Quantized": os.path.join("models", "optimized", "model_int8.tflite")
    }

    for name, path in outputs.items():
        quantize_model(model_path, path)

    return outputs
