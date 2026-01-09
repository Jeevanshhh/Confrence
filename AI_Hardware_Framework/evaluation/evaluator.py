import os
import time
import numpy as np
import tensorflow as tf


def get_model_size_kb(path):
    return os.path.getsize(path) / 1024.0


def _prepare_input_for_interpreter(interpreter, input_data_float32):
    # Handle quantized or float models by reading quantization params
    input_details = interpreter.get_input_details()[0]
    q_params = input_details.get('quantization', (0.0, 0))
    scale, zero_point = q_params
    dtype = input_details['dtype']

    if scale and zero_point:
        # quantize
        input_quant = (input_data_float32 / scale + zero_point).astype(dtype)
        return input_quant
    else:
        return input_data_float32.astype(dtype)


def simulate_latency(model_path, runs=20):
    interpreter = tf.lite.Interpreter(model_path=model_path)
    interpreter.allocate_tensors()

    input_details = interpreter.get_input_details()[0]
    input_shape = input_details['shape']

    # Create random float input in [0,1] and convert if model is quantized
    dummy_float = np.random.rand(*input_shape).astype('float32')
    dummy_input = _prepare_input_for_interpreter(interpreter, dummy_float)

    start = time.time()
    for _ in range(runs):
        interpreter.set_tensor(input_details['index'], dummy_input)
        interpreter.invoke()
    end = time.time()

    return ((end - start) / runs) * 1000.0


def check_compatibility(size_kb, latency_ms, hardware):
    # hardware flash_kb and latency_ms are thresholds
    if size_kb > hardware["flash_kb"]:
        return False
    if latency_ms > hardware["latency_ms"]:
        return False
    return True
