import random
import string

def factorial(n):
    """Calculate the factorial of a number."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def generate_random_filename(extension=".py"):
    """Generate a random filename with the given extension."""
    random_chars = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    return f"factorial_func_{random_chars}{extension}"

def save_factorial_function():
    """Save the factorial function to a randomly named file."""
    filename = generate_random_filename()
    
    function_code = '''
def factorial(n):
    """Calculate the factorial of a number."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

# Example usage
if __name__ == "__main__":
    num = 5
    print(f"The factorial of {num} is {factorial(num)}")
'''
    
    with open(filename, 'w') as f:
        f.write(function_code)
    
    print(f"Function saved to {filename}")
    return filename

# Execute the function
if __name__ == "__main__":
    saved_file = save_factorial_function()