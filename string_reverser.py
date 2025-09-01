import random
import string

def reverse_string(s):
    """
    Reverses the given string.
    
    Args:
        s (str): The string to be reversed.
        
    Returns:
        str: The reversed string.
    """
    return s[::-1]

def generate_random_filename():
    """
    Generates a random filename with .py extension.
    
    Returns:
        str: A random filename.
    """
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_name}.py"

# Example usage
if __name__ == "__main__":
    # Generate a random filename
    filename = generate_random_filename()
    print(f"Random filename: {filename}")
    
    # Test the reverse function
    test_string = "Hello, World!"
    reversed_string = reverse_string(test_string)
    print(f"Original: {test_string}")
    print(f"Reversed: {reversed_string}")