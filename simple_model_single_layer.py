#!/usr/bin/env python3
"""
Simple Model Representation in Python
This is a basic representation of a model with a single layer concept.
"""

import numpy as np
import pickle

class SimpleModel:
    def __init__(self, input_size=8, output_size=1):
        """Initialize a simple model with random weights"""
        self.input_size = input_size
        self.output_size = output_size
        # Initialize random weights and bias
        self.weights = np.random.randn(input_size, output_size)
        self.bias = np.random.randn(output_size)
    
    def forward(self, X):
        """Forward pass through the model"""
        # Simple linear transformation followed by sigmoid activation
        z = np.dot(X, self.weights) + self.bias
        # Sigmoid activation
        return 1 / (1 + np.exp(-z))
    
    def predict(self, X):
        """Make predictions"""
        return self.forward(X)
    
    def save_model(self, filepath):
        """Save the model to a file"""
        with open(filepath, 'wb') as f:
            pickle.dump({
                'weights': self.weights,
                'bias': self.bias,
                'input_size': self.input_size,
                'output_size': self.output_size
            }, f)
        print(f"Model saved to {filepath}")
    
    def load_model(self, filepath):
        """Load the model from a file"""
        with open(filepath, 'rb') as f:
            data = pickle.load(f)
            self.weights = data['weights']
            self.bias = data['bias']
            self.input_size = data['input_size']
            self.output_size = data['output_size']
        print(f"Model loaded from {filepath}")

def main():
    # Create a simple model
    model = SimpleModel(input_size=8, output_size=1)
    
    # Generate some dummy data
    X_train = np.random.random((100, 8))
    
    # Make predictions
    predictions = model.predict(X_train)
    print(f"Generated predictions shape: {predictions.shape}")
    print(f"Sample predictions: {predictions[:5].flatten()}")
    
    # Save the model
    model.save_model('simple_model.pkl')
    
    # Create another instance and load the model
    loaded_model = SimpleModel()
    loaded_model.load_model('simple_model.pkl')
    
    # Verify the loaded model works
    test_predictions = loaded_model.predict(X_train[:5])
    print(f"Loaded model predictions: {test_predictions.flatten()}")

if __name__ == "__main__":
    main()
    print("Simple model created and saved successfully!")