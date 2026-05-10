"""
Task: 01 - MNIST Dataset Loading and Classification
Student Name: Gideon
Date: May 2026
Description: Downloads the MNIST dataset and trains a simple Neural Network 
             to classify handwritten digits (0-9).
"""

import tensorflow as tf
import matplotlib.pyplot as plt

def main():
    print("--- (a) Downloading and Loading MNIST Dataset ---")
    # Load the MNIST dataset directly via Keras
    mnist = tf.keras.datasets.mnist
    (x_train, y_train), (x_test, y_test) = mnist.load_data()

    # Normalize the pixel values to be between 0 and 1
    x_train, x_test = x_train / 255.0, x_test / 255.0
    print(f"Dataset loaded! Training samples: {len(x_train)}, Test samples: {len(x_test)}")

    print("\n--- (b) Distinguishing Digits 0-9 ---")
    # Build a simple Sequential Neural Network
    model = tf.keras.models.Sequential([
        tf.keras.layers.Flatten(input_shape=(28, 28)), # Flatten 2D image to 1D
        tf.keras.layers.Dense(128, activation='relu'), # Hidden layer
        tf.keras.layers.Dropout(0.2),                  # Prevent overfitting
        tf.keras.layers.Dense(10, activation='softmax')# Output layer (10 digits)
    ])

    # Compile the model
    model.compile(optimizer='adam',
                  loss='sparse_categorical_crossentropy',
                  metrics=['accuracy'])

    # Train the model
    print("Training the model...")
    model.fit(x_train, y_train, epochs=5)

    # Evaluate the model
    print("\nEvaluating model on test data...")
    test_loss, test_acc = model.evaluate(x_test,  y_test, verbose=2)
    print(f"Test Accuracy: {test_acc*100:.2f}%")

if __name__ == "__main__":
    main()
