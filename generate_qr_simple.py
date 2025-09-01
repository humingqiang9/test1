import qrcode
import random
import string
import sys

def generate_qr_code(url):
    # Generate a random filename
    filename = ''.join(random.choices(string.ascii_letters + string.digits, k=10)) + '.png'
    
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
    
    # Create an image from the QR code
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Save the image with the random filename
    img.save(filename)
    
    print(f"QR code for {url} saved as {filename}")
    return filename

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python generate_qr_simple.py <URL>")
        sys.exit(1)
    
    url = sys.argv[1]
    generate_qr_code(url)