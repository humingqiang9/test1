#!/usr/bin/env python3
"""
OpenCV Image Loader and Displayer
This script creates a sample image and saves it with a random name.
Since this might run in a headless environment, we'll skip the display part.
"""

import cv2
import numpy as np
import uuid
import os

def create_sample_image():
    """Create a sample image with shapes and text"""
    # Create a black image
    img = np.zeros((400, 600, 3), dtype=np.uint8)
    
    # Draw a blue rectangle
    cv2.rectangle(img, (50, 50), (200, 150), (255, 0, 0), -1)
    
    # Draw a green circle
    cv2.circle(img, (400, 100), 50, (0, 255, 0), -1)
    
    # Draw a red line
    cv2.line(img, (0, 300), (600, 300), (0, 0, 255), 5)
    
    # Add some text
    cv2.putText(img, 'OpenCV Demo', (150, 350), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    
    return img

def main():
    # Create a sample image
    print("Creating a sample image...")
    image = create_sample_image()
    
    # Generate a random filename for saving
    random_filename = f"opencv_image_{uuid.uuid4().hex}.jpg"
    
    # Save the image
    success = cv2.imwrite(random_filename, image)
    
    if success:
        print(f"Image saved successfully as {random_filename}")
        print(f"File size: {os.path.getsize(random_filename)} bytes")
        
        # Show image information
        print(f"Image dimensions: {image.shape[1]}x{image.shape[0]} pixels")
        print(f"Image channels: {image.shape[2]}")
    else:
        print("Failed to save the image")
    
    return random_filename

if __name__ == "__main__":
    filename = main()
    print(f"Script completed. Image saved as: {filename}")