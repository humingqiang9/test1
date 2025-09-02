import random
import string

def reverse_string(s):
    """
    Reverses the given string.
    
    Args:
        s (str): The string to reverse.
        
    Returns:
        str: The reversed string.
    """
    return s[::-1]

def generate_random_filename():
    """Generates a random filename with .py extension."""
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_name}.py"

if __name__ == "__main__":
    # Example usage
    test_string = "Hello, World!"
    reversed_str = reverse_string(test_string)
    print(f"Original: {test_string}")
    print(f"Reversed: {reversed_str}")
    
    # Print the filename for reference
    filename = generate_random_filename()
    print(f"Random filename would be: {filename}")