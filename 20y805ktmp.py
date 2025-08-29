import random
import string

def is_prime(n):
    """
    Check if a number is prime.
    
    Args:
        n (int): The number to check.
        
    Returns:
        bool: True if the number is prime, False otherwise.
    """
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    
    # Check for divisors from 5 to sqrt(n)
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
        
    return True

def generate_random_filename():
    """Generate a random filename with .py extension."""
    random_chars = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_chars}.py"

# Example usage
if __name__ == "__main__":
    # Test the function
    test_numbers = [2, 3, 4, 17, 25, 29, 97, 100]
    for num in test_numbers:
        result = is_prime(num)
        print(f"{num} is {'prime' if result else 'not prime'}")
    
    # Generate and print a random filename
    filename = generate_random_filename()
    print(f"\nRandom filename: {filename}")