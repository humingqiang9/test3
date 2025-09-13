from PIL import Image
import numpy as np

# Create a simple image (red, green, blue squares)
img_array = np.zeros((300, 300, 3), dtype=np.uint8)

# Red square
img_array[0:100, 0:100, 0] = 255

# Green square
img_array[100:200, 100:200, 1] = 255

# Blue square
img_array[200:300, 200:300, 2] = 255

# Create and save the image
img = Image.fromarray(img_array)
img.save('/workspace/sample_image.png')
print("Sample image created successfully!")