import torch
import torch.nn as nn
import torch.nn.functional as F

class BinaryClassifier(nn.Module):
    """
    A simple feedforward neural network for binary classification.
    
    The network consists of:
    - Input layer (10 features)
    - Hidden layer 1 (64 neurons with ReLU activation)
    - Hidden layer 2 (32 neurons with ReLU activation)
    - Dropout layer (0.2 dropout rate)
    - Output layer (1 neuron with sigmoid activation for binary classification)
    """
    
    def __init__(self, input_size=10, hidden_size1=64, hidden_size2=32, dropout_rate=0.2):
        super(BinaryClassifier, self).__init__()
        
        # Define the layers
        self.fc1 = nn.Linear(input_size, hidden_size1)
        self.fc2 = nn.Linear(hidden_size1, hidden_size2)
        self.dropout = nn.Dropout(dropout_rate)
        self.fc3 = nn.Linear(hidden_size2, 1)
        
    def forward(self, x):
        """
        Forward pass through the network.
        
        Args:
            x (torch.Tensor): Input tensor of shape (batch_size, input_size)
            
        Returns:
            torch.Tensor: Output tensor of shape (batch_size, 1) with values between 0 and 1
        """
        # Pass through first hidden layer with ReLU activation
        x = F.relu(self.fc1(x))
        
        # Pass through second hidden layer with ReLU activation
        x = F.relu(self.fc2(x))
        
        # Apply dropout for regularization
        x = self.dropout(x)
        
        # Output layer with sigmoid activation for binary classification
        x = torch.sigmoid(self.fc3(x))
        
        return x

# Example usage:
if __name__ == "__main__":
    # Create an instance of the model
    model = BinaryClassifier()
    
    # Create a sample input tensor (batch_size=5, input_size=10)
    sample_input = torch.randn(5, 10)
    
    # Forward pass
    output = model(sample_input)
    
    print(f"Input shape: {sample_input.shape}")
    print(f"Output shape: {output.shape}")
    print(f"Sample output values: {output.squeeze().detach().numpy()}")
    
    # Count parameters
    total_params = sum(p.numel() for p in model.parameters())
    trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
    
    print(f"\nTotal parameters: {total_params}")
    print(f"Trainable parameters: {trainable_params}")