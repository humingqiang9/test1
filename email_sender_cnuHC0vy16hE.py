import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import secrets
import string

def generate_random_filename(length=10):
    """Generate a random filename with specified length"""
    chars = string.ascii_letters + string.digits
    random_string = ''.join(secrets.choice(chars) for _ in range(length))
    return f"email_sender_{random_string}.py"

def send_email(sender_email, sender_password, recipient_email, subject, body, smtp_server="smtp.gmail.com", smtp_port=587):
    """
    Send an email using SMTP
    
    Args:
        sender_email (str): Sender's email address
        sender_password (str): Sender's email password or app password
        recipient_email (str): Recipient's email address
        subject (str): Email subject
        body (str): Email body
        smtp_server (str): SMTP server address
        smtp_port (int): SMTP server port
    """
    
    # Create message
    message = MIMEMultipart("alternative")
    message["Subject"] = subject
    message["From"] = sender_email
    message["To"] = recipient_email
    
    # Create the plain-text part of the message
    text_part = MIMEText(body, "plain")
    message.attach(text_part)
    
    # Create secure connection with server and send email
    try:
        # Create SMTP session
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()  # Enable security
        server.login(sender_email, sender_password)  # Login with sender's email and password
        server.sendmail(sender_email, recipient_email, message.as_string())  # Send email
        server.quit()  # Terminate the session
        print("Email sent successfully!")
    except Exception as e:
        print(f"Error occurred: {e}")

# Example usage (commented out for safety)
# send_email(
#     sender_email="your_email@gmail.com",
#     sender_password="your_password",
#     recipient_email="recipient@example.com",
#     subject="Test Email",
#     body="This is a test email sent using Python!"
# )

# Generate and print a random filename
random_filename = generate_random_filename()
print(f"Random filename generated: {random_filename}")