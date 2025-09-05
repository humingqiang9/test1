import cv2
import random
import string
import os

# Load the image
image = cv2.imread('test_image.png')

# Check if image was loaded successfully
if image is None:
    print("Error: Could not load image. Please check the file path.")
    exit()

print("Image loaded successfully!")

# Since we're in a headless environment, we'll skip the display part
# cv2.imshow('Loaded Image', image)
# print("Image displayed. Press any key to close the window.")
# cv2.waitKey(0)  # Wait for a key press
# cv2.destroyAllWindows()  # Close all OpenCV windows

# Generate a random filename for saving
random_filename = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10)) + '.jpg'

# Save the image with the random filename
cv2.imwrite(random_filename, image)
print(f"Image saved as: {random_filename}")

# Verify the saved file exists
if os.path.exists(random_filename):
    print("File saved successfully!")
else:
    print("Error: File was not saved.")