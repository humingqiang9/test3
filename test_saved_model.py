import numpy as np
import pickle

# Sigmoid activation function (needed for prediction)
def sigmoid(x):
    return 1 / (1 + np.exp(-np.clip(x, -500, 500)))

# Load the saved model
with open('simple_numpy_model.pkl', 'rb') as f:
    model_data = pickle.load(f)

weights = model_data['weights']
bias = model_data['bias']

print("Model loaded successfully!")
print(f"Weight matrix shape: {weights.shape}")
print(f"Bias vector shape: {bias.shape}")

# Make predictions with new data
X_new = np.random.randn(3, model_data['input_size'])
z = np.dot(X_new, weights) + bias
predictions = sigmoid(z)

print("\nPredictions with new data:")
for i in range(3):
    print(f"Input: {X_new[i]}, Prediction: {predictions[i][0]:.4f}")