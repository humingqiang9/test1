#!/usr/bin/env python3
"""
QR Code Generator Script
Generates a QR code for a given URL and saves it with a random filename.
"""

import qrcode
import random
import string
import os

def generate_random_filename(extension=".png"):
    """Generate a random filename with the specified extension."""
    # Generate a random string of 10 characters
    random_str = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
    return f"qr_{random_str}{extension}"

def generate_qr_code(url, filename=None):
    """Generate a QR code for the given URL and save it to a file."""
    # If no filename is provided, generate a random one
    if filename is None:
        filename = generate_random_filename()
    
    # Create QR code instance
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    
    # Add data to the QR code
    qr.add_data(url)
    qr.make(fit=True)
    
    # Create an image from the QR code instance
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Save the image
    img.save(filename)
    print(f"QR code for {url} saved as {filename}")
    return filename

if __name__ == "__main__":
    # Example URL (you can change this to any URL you want)
    url = "https://www.example.com"
    
    # Generate QR code with a random filename
    generated_file = generate_qr_code(url)
    
    # Print the absolute path of the generated file
    abs_path = os.path.abspath(generated_file)
    print(f"Absolute path: {abs_path}")