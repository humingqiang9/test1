import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import numpy as np

def create_model():
    # Create a Sequential model
    model = keras.Sequential([
        # Add one dense layer with 10 units and ReLU activation
        # Input shape is 8 features (example)
        layers.Dense(10, activation='relu', input_shape=(8,)),
        # Add an output layer for binary classification
        layers.Dense(1, activation='sigmoid')
    ])
    
    # Compile the model
    model.compile(
        optimizer='adam',
        loss='binary_crossentropy',
        metrics=['accuracy']
    )
    
    return model

# Create and display model summary
model = create_model()
model.summary()

# Save the model
model.save('my_model.h5')
print("Model saved successfully!")