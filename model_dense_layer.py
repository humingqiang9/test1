import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import numpy as np

# Create a Sequential model
model = keras.Sequential()

# Add one dense layer with 10 units and ReLU activation
# Input shape is 5 features
model.add(layers.Dense(10, activation='relu', input_shape=(5,)))

# Add an output layer for binary classification
model.add(layers.Dense(1, activation='sigmoid'))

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
model.fit(X_train, y_train, epochs=5, batch_size=10)

# Save the model
model.save('my_model.h5')

print("Model created and trained successfully!")