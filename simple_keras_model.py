import tensorflow as tf
from tensorflow import keras
import numpy as np
import os

try:
    # Create a simple Keras model with one dense layer
    model = keras.Sequential([
        keras.layers.Dense(10, activation='relu', input_shape=(5,)),  # Dense layer with 10 units
        keras.layers.Dense(1, activation='sigmoid')  # Output layer for binary classification
    ])

    # Compile the model
    model.compile(optimizer='adam',
                  loss='binary_crossentropy',
                  metrics=['accuracy'])

    # Display model summary
    model.summary()

    # Generate some dummy data for demonstration
    X_train = np.random.random((100, 5))
    y_train = np.random.randint(2, size=(100, 1))

    # Train the model for a few epochs
    model.fit(X_train, y_train, epochs=5, batch_size=32)

    # Save the model
    model.save('simple_dense_model.h5')
    
    # Check if file was created
    if os.path.exists('simple_dense_model.h5'):
        print("Model created and saved successfully!")
    else:
        print("Model file was not created.")
        
except Exception as e:
    print(f"An error occurred: {e}")