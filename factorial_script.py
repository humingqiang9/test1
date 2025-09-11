import random
import string


def factorial(n):
    """
    Calculate the factorial of a number.
    
    Args:
        n (int): A non-negative integer
    
    Returns:
        int: The factorial of n
    
    Raises:
        ValueError: If n is negative
        TypeError: If n is not an integer
    """
    if not isinstance(n, int):
        raise TypeError("Input must be an integer")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


def generate_random_filename():
    """Generate a random filename with .py extension."""
    return ''.join(random.choices(string.ascii_lowercase, k=10)) + '.py'


if __name__ == "__main__":
    # Example usage
    num = 5
    result = factorial(num)
    print(f"The factorial of {num} is {result}")
    
    # Generate random filename
    filename = generate_random_filename()
    print(f"Random filename: {filename}")