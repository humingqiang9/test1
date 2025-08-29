import re

def validate_email(email):
    """
    Validates an email address using regex pattern.
    
    Args:
        email (str): The email address to validate
        
    Returns:
        bool: True if email is valid, False otherwise
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

# Test the function with some examples
test_emails = [
    "user@example.com",
    "test.email+tag@domain.co.uk",
    "user123@sub.domain.org",
    "plainaddress",
    "@missingdomain.com",
    "missing@.com",
    "missing@domain."
]

print("Email Validation Results:")
print("-" * 30)
for email in test_emails:
    result = validate_email(email)
    print(f"{email:<30} -> {'Valid' if result else 'Invalid'}")