import qrcode
import random
import string

def generate_random_filename():
    """Generate a random filename with .png extension"""
    # Generate a random string of 10 characters
    random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
    return f"{random_string}.png"

def generate_qr_code(url):
    """Generate a QR code for the given URL and save it with a random filename"""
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
    
    # Generate a random filename
    filename = generate_random_filename()
    
    # Save the image
    img.save(filename)
    
    return filename

if __name__ == "__main__":
    # Get URL from user input
    url = input("Enter the URL to generate QR code for: ")
    
    # If no URL is provided, use a default one
    if not url:
        url = "https://www.example.com"
        print("No URL provided. Using default URL: https://www.example.com")
    
    # Generate QR code and save it
    filename = generate_qr_code(url)
    
    print(f"QR code for {url} has been saved as {filename}")