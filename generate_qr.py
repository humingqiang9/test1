import qrcode
import random
import string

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
    
    # Create an image from the QR code instance
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Save the image with the random filename
    img.save(filename)
    
    return filename

if __name__ == "__main__":
    # Example URL - you can change this to any URL you want
    url = "https://www.example.com"
    
    # Generate and save the QR code
    filename = generate_qr_code(url)
    
    print(f"QR code for {url} has been saved as {filename}")