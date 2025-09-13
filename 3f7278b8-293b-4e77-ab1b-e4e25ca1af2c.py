import cv2
import uuid
import os

# Load the image
image_path = '/workspace/sample_image.png'
image = cv2.imread(image_path)

# Check if image was loaded successfully
if image is None:
    print(f"Error: Could not load image from {image_path}")
    exit()

# Print image information
print(f"Image loaded successfully!")
print(f"Image dimensions: {image.shape}")

# Generate a random filename
random_filename = str(uuid.uuid4()) + '.jpg'

# Save the image with the random filename
cv2.imwrite(random_filename, image)
print(f"Image saved as {random_filename}")

# Confirm the file was saved
if os.path.exists(random_filename):
    print("File saved successfully!")
else:
    print("Error: File was not saved.")