import smtplib
import random
import time
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email(sender_email, sender_password, recipient_email, subject, body):
    """
    Send an email using Gmail's SMTP server
    
    Args:
        sender_email (str): The sender's email address
        sender_password (str): The sender's email password or app password
        recipient_email (str): The recipient's email address
        subject (str): The subject of the email
        body (str): The body content of the email
    """
    
    # Create message container
    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = recipient_email
    message["Subject"] = subject
    
    # Add body to email
    message.attach(MIMEText(body, "plain"))
    
    # Gmail SMTP configuration
    smtp_server = "smtp.gmail.com"
    port = 587  # For starttls
    
    try:
        # Create SMTP session
        server = smtplib.SMTP(smtp_server, port)
        server.starttls()  # Enable security
        server.login(sender_email, sender_password)
        
        # Send email
        text = message.as_string()
        server.sendmail(sender_email, recipient_email, text)
        server.quit()
        
        print("Email sent successfully!")
        
    except Exception as e:
        print(f"Error occurred: {e}")

# Example usage (commented out for safety)
# send_email(
#     "your_email@gmail.com",
#     "your_password",
#     "recipient@example.com",
#     "Test Subject",
#     "This is a test email sent using Python."
# )