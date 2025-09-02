import qrcode
import random
import string

def generate_random_filename(length=10, extension=".png"):
    """Generate a random filename with specified length and extension."""
    characters = string.ascii_letters + string.digits
    random_string = ''.join(random.choice(characters) for _ in range(length))
    return random_string + extension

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
    # Example usage
    url = input("Enter the URL to generate QR code for: ")
    if not url:
        url = "https://www.example.com"  # Default URL if none provided
    
    # Generate QR code with random filename
    generated_filename = generate_qr_code(url)
    print(f"QR code successfully generated and saved as: {generated_filename}")