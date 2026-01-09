import tensorflow as tf
from tensorflow.keras import layers, models
import os

# Train a simple CNN on MNIST and save as SavedModel
(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()

x_train = x_train.reshape(-1, 28, 28, 1).astype("float32") / 255.0
x_test = x_test.reshape(-1, 28, 28, 1).astype("float32") / 255.0

model = models.Sequential([
    layers.Conv2D(32, (3,3), activation='relu', input_shape=(28,28,1)),
    layers.MaxPooling2D(2,2),
    layers.Conv2D(64, (3,3), activation='relu'),
    layers.MaxPooling2D(2,2),
    layers.Flatten(),
    layers.Dense(128, activation='relu'),
    layers.Dense(10, activation='softmax')
])

model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

model.fit(x_train, y_train, epochs=3, validation_split=0.1)

loss, acc = model.evaluate(x_test, y_test)
print("Baseline Accuracy:", acc)

os.makedirs(os.path.join("models", "baseline"), exist_ok=True)
model.save(os.path.join("models", "baseline", "baseline_model"))
print("Saved baseline model to models/baseline/baseline_model")
