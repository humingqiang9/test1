import cv2
import numpy as np

# Create a sample image (black background with a white rectangle)
image = np.zeros((400, 400, 3), dtype=np.uint8)
cv2.rectangle(image, (100, 100), (300, 300), (255, 255, 255), -1)

# Save the image with a random name
import random
import string

# Generate a random filename
random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
filename = f"{random_name}.jpg"

cv2.imwrite(filename, image)
print(f"Image saved as {filename}")