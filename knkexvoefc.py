import cv2
import sys
import os

def main():
    # Check if image file exists
    if not os.path.exists('sample_image.png'):
        print("Error: sample_image.png not found.")
        sys.exit(1)
    
    # Load an image from file
    image = cv2.imread('sample_image.png')
    
    # Check if image was loaded successfully
    if image is None:
        print("Error: Could not load image. Please check the file path.")
        sys.exit(1)
    
    print("Image loaded successfully!")
    print(f"Image dimensions: {image.shape[0]}x{image.shape[1]} pixels")
    
    # Display information about the image (since we can't display it visually)
    print("Image display is not available in this environment.")
    print("Pixel value at (150, 150):", image[150, 150])
    
    # Save the image with a new name
    success = cv2.imwrite('output_image.jpg', image)
    if success:
        print("Image saved as output_image.jpg")
    else:
        print("Error: Could not save image.")

if __name__ == "__main__":
    main()