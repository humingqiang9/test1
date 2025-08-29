import qrcode
import random
import string
import sys

def generate_qr_code(url, filename_length=10):
    """
    Generate a QR code for a given URL and save it with a random filename.
    
    Args:
        url (str): The URL to encode in the QR code.
        filename_length (int): Length of the random filename (default: 10).
    
    Returns:
        str: The filename of the saved QR code image.
    """
    # Generate a random filename
    filename = ''.join(random.choices(string.ascii_letters + string.digits, k=filename_length)) + '.png'
    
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
    
    return filename

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python generate_qr_cli.py <url>")
        sys.exit(1)
    
    url = sys.argv[1]
    filename = generate_qr_code(url)
    print(f"QR code saved as {filename}")