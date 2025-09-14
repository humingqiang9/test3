import numpy as np
import pickle

# Create a simple neural network class with one dense layer using only NumPy
class SimpleModel:
    def __init__(self, input_size, output_size):
        # Initialize weights and bias with small random values
        self.weights = np.random.randn(input_size, output_size) * 0.01
        self.bias = np.zeros((1, output_size))
        
    def sigmoid(self, x):
        # Sigmoid activation function
        return 1 / (1 + np.exp(-np.clip(x, -500, 500)))  # Clipping to prevent overflow
    
    def forward(self, X):
        # Forward pass
        self.z = np.dot(X, self.weights) + self.bias
        self.a = self.sigmoid(self.z)
        return self.a
    
    def backward(self, X, y, output):
        # Calculate gradients
        m = X.shape[0]
        dz = output - y
        dw = (1/m) * np.dot(X.T, dz)
        db = (1/m) * np.sum(dz, axis=0, keepdims=True)
        return dw, db
    
    def update_parameters(self, dw, db, learning_rate):
        # Update weights and bias
        self.weights -= learning_rate * dw
        self.bias -= learning_rate * db
    
    def train(self, X, y, epochs, learning_rate):
        # Training loop
        print("Training the model...")
        for i in range(epochs):
            # Forward pass
            output = self.forward(X)
            
            # Calculate loss (Binary Cross Entropy)
            m = X.shape[0]
            loss = -(1/m) * np.sum(y * np.log(output + 1e-15) + (1-y) * np.log(1 - output + 1e-15))
            
            # Backward pass
            dw, db = self.backward(X, y, output)
            
            # Update parameters
            self.update_parameters(dw, db, learning_rate)
            
            if i % 10 == 0:
                print(f'Epoch [{i}/{epochs}], Loss: {loss:.4f}')
    
    def predict(self, X):
        # Prediction function
        return self.forward(X)

# Create an instance of the model
input_size = 5
output_size = 1
model = SimpleModel(input_size, output_size)

# Display model information
print("Model initialized with weights shape:", model.weights.shape)
print("Model initialized with bias shape:", model.bias.shape)

# Generate some dummy training data
np.random.seed(42)  # For reproducible results
X_train = np.random.randn(100, input_size)
y_train = (X_train.sum(axis=1, keepdims=True) > 0).astype(float)  # Simple classification rule

# Train the model
model.train(X_train, y_train, epochs=100, learning_rate=0.1)

# Test the model with some sample data
X_test = np.random.randn(5, input_size)
predictions = model.predict(X_test)
print("\nSample predictions:")
for i in range(5):
    print(f"Input: {X_test[i]}, Prediction: {predictions[i][0]:.4f}")

# Save the model parameters
model_data = {
    'weights': model.weights,
    'bias': model.bias,
    'input_size': input_size,
    'output_size': output_size
}

with open('simple_numpy_model.pkl', 'wb') as f:
    pickle.dump(model_data, f)

print("\nModel created and saved successfully as 'simple_numpy_model.pkl'!")