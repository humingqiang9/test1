from sklearn.neural_network import MLPClassifier
import numpy as np
import joblib

# Create a simple neural network model with one hidden layer (similar to a dense layer)
# This is a classifier with 10 hidden units
model = MLPClassifier(hidden_layer_sizes=(10,), activation='relu', solver='adam', max_iter=100)

# Generate some dummy data for demonstration
X_train = np.random.random((100, 5))
y_train = np.random.randint(2, size=(100,))

# Train the model
model.fit(X_train, y_train)

# Display some information about the model
print("Model trained successfully!")
print(f"Number of layers: {model.n_layers_}")
print(f"Classes: {model.classes_}")

# Save the model
joblib.dump(model, 'simple_model.pkl')

print("Model saved as simple_model.pkl")