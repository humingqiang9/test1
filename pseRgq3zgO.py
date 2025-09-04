# model_dense_layer.py
# This script defines a Keras model with one dense layer
# Note: This is a code template and requires TensorFlow to run

def create_model():
    """
    Creates a simple Keras model with one dense layer
    """
    try:
        import tensorflow as tf
        from tensorflow import keras
        from tensorflow.keras import layers
        
        # Create a simple Keras model with one dense layer
        model = keras.Sequential([
            layers.Dense(10, activation='relu', input_shape=(5,)),  # Dense layer with 10 units
            layers.Dense(1, activation='sigmoid')  # Output layer for binary classification
        ])
        
        # Compile the model
        model.compile(optimizer='adam',
                      loss='binary_crossentropy',
                      metrics=['accuracy'])
        
        # Display model summary
        model.summary()
        
        return model
    except ImportError:
        print("TensorFlow is not installed. Please install it to use this model.")
        return None

if __name__ == "__main__":
    model = create_model()
    if model:
        print("Model created successfully!")
        # Save the model (uncomment when TensorFlow is available)
        # model.save('my_model.h5')
        # print("Model saved as my_model.h5")
    else:
        print("Failed to create model due to missing dependencies.")