#!/usr/bin/env python3
"""
Simple Linear Regression with TensorFlow
This script demonstrates how to build and train a basic linear regression model using TensorFlow.
"""

import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt

# Generate synthetic data for linear regression
np.random.seed(42)
X = np.random.randn(100, 1).astype(np.float32)
y = 2 * X + 1 + 0.1 * np.random.randn(100, 1).astype(np.float32)  # y = 2x + 1 + noise

# Define the model parameters
W = tf.Variable(tf.random.normal([1]), name='weight')
b = tf.Variable(tf.zeros([1]), name='bias')

# Define the linear regression model
def linear_regression(x):
    return W * x + b

# Define the loss function (Mean Squared Error)
def mean_squared_error(y_pred, y_true):
    return tf.reduce_mean(tf.square(y_pred - y_true))

# Define the optimizer
optimizer = tf.optimizers.SGD(learning_rate=0.01)

# Training function
def train_step(x, y):
    with tf.GradientTape() as tape:
        predictions = linear_regression(x)
        loss = mean_squared_error(predictions, y)
    
    # Compute gradients
    gradients = tape.gradient(loss, [W, b])
    
    # Update weights
    optimizer.apply_gradients(zip(gradients, [W, b]))
    
    return loss

# Training loop
print("Training the linear regression model...")
epochs = 100
for epoch in range(epochs):
    loss = train_step(X, y)
    
    if (epoch + 1) % 10 == 0:
        print(f"Epoch: {epoch+1}, Loss: {loss:.4f}")

print(f"\nFinal parameters:")
print(f"Weight (W): {W.numpy()[0]:.4f}")
print(f"Bias (b): {b.numpy()[0]:.4f}")
print(f"True values: Weight = 2.0, Bias = 1.0")

# Visualize the results
plt.figure(figsize=(10, 6))
plt.scatter(X, y, label='Data points')
plt.plot(X, linear_regression(X).numpy(), 'r-', label='Fitted line')
plt.xlabel('X')
plt.ylabel('y')
plt.legend()
plt.title('Linear Regression with TensorFlow')
plt.savefig('linear_regression_result.png')
print("\nPlot saved as 'linear_regression_result.png'")