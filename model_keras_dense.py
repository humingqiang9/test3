import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import numpy as np

# Create a simple Keras model with one dense layer
model = keras.Sequential([
    layers.Dense(10, activation='relu', input_shape=(5,)),  # Dense layer with 10 units
    layers.Dense(1, activation='sigmoid')  # Output layer for binary classification
])

# Compile the model
model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

# Display model summary
model.summary()

# Generate some dummy data for demonstration
X_train = np.random.random((100, 5))
y_train = np.random.randint(2, size=(100, 1))

# Train the model for a few epochs
print("Training the model...")
model.fit(X_train, y_train, epochs=5, verbose=1)

# Save the model
model.save('my_model.h5')
print("Model saved as my_model.h5")

# For demonstration, also save the architecture as JSON
model_json = model.to_json()
with open("model_architecture.json", "w") as json_file:
    json_file.write(model_json)
print("Model architecture saved as model_architecture.json")