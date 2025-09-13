import torch
import torch.nn as nn
import torch.optim as optim

# Force CPU usage to avoid CUDA issues
device = torch.device('cpu')

class BinaryClassifier(nn.Module):
    def __init__(self, input_size, hidden_size):
        super(BinaryClassifier, self).__init__()
        self.network = nn.Sequential(
            nn.Linear(input_size, hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size, hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size, 1),
            nn.Sigmoid()
        )
    
    def forward(self, x):
        return self.network(x)

# Example usage:
# model = BinaryClassifier(input_size=10, hidden_size=32)
# criterion = nn.BCELoss()
# optimizer = optim.Adam(model.parameters(), lr=0.001)

if __name__ == "__main__":
    # Create a model instance
    model = BinaryClassifier(input_size=10, hidden_size=32)
    model.to(device)
    print(model)
    
    # Create some dummy data
    X = torch.randn(32, 10)  # 32 samples, 10 features
    X = X.to(device)
    y = torch.randint(0, 2, (32, 1)).float()  # 32 binary labels
    y = y.to(device)
    
    # Forward pass
    outputs = model(X)
    print(f"Output shape: {outputs.shape}")
    print(f"Device: {device}")
