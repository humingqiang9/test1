import torch
import torch.nn as nn
import torch.nn.functional as F

class BinaryClassifier(nn.Module):
    """
    A simple feedforward neural network for binary classification.
    
    The network has an input layer, one hidden layer, and an output layer.
    It uses ReLU activation in the hidden layer and sigmoid activation 
    in the output layer for binary classification.
    """
    
    def __init__(self, input_size, hidden_size):
        """
        Initialize the neural network.
        
        Args:
            input_size (int): Number of input features
            hidden_size (int): Number of neurons in the hidden layer
        """
        super(BinaryClassifier, self).__init__()
        self.input_size = input_size
        self.hidden_size = hidden_size
        
        # Define layers
        self.fc1 = nn.Linear(input_size, hidden_size)
        self.fc2 = nn.Linear(hidden_size, 1)  # Output layer for binary classification
        
    def forward(self, x):
        """
        Forward pass through the network.
        
        Args:
            x (torch.Tensor): Input tensor of shape (batch_size, input_size)
            
        Returns:
            torch.Tensor: Output tensor of shape (batch_size, 1)
        """
        # Pass through first layer and apply ReLU activation
        x = F.relu(self.fc1(x))
        
        # Pass through output layer and apply sigmoid activation
        x = torch.sigmoid(self.fc2(x))
        
        return x

# Example usage:
# model = BinaryClassifier(input_size=10, hidden_size=5)
# input_data = torch.randn(32, 10)  # Batch of 32 samples with 10 features each
# output = model(input_data)
# print(output.shape)  # Should be torch.Size([32, 1])