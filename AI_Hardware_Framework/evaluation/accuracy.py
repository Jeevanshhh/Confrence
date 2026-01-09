import tensorflow as tf
import numpy as np


def evaluate_tflite_model(model_path, x_test, y_test):
    interpreter = tf.lite.Interpreter(model_path=model_path)
    interpreter.allocate_tensors()

    input_details = interpreter.get_input_details()[0]
    output_details = interpreter.get_output_details()[0]

    input_dtype = input_details['dtype']
    input_index = input_details['index']
    output_index = output_details['index']

    correct = 0
    total = len(x_test)

    for i in range(total):
        input_float = x_test[i:i+1].astype('float32')

        # Safely handle quantized inputs
        quant_params = input_details.get('quantization', None)
        if quant_params and len(quant_params) > 0 and quant_params[0] != 0:
            scale, zero_point = quant_params
            input_q = (input_float / scale + zero_point).astype(input_dtype)
            interpreter.set_tensor(input_index, input_q)
        else:
            # For float or unquantized models, directly cast
            interpreter.set_tensor(input_index, input_float.astype(input_dtype))

        interpreter.invoke()
        output = interpreter.get_tensor(output_index)

        # Safely handle quantized outputs
        out_quant_params = output_details.get('quantization', None)
        if out_quant_params and len(out_quant_params) > 0 and out_quant_params[0] != 0:
            out_scale, out_zero = out_quant_params
            output = out_scale * (output.astype('float32') - out_zero)

        if np.argmax(output) == int(y_test[i]):
            correct += 1

    return correct / total
