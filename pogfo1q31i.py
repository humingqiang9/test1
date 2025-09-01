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
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    # Check odd divisors up to sqrt(n)
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def generate_random_filename():
    """Generate a random filename with .py extension."""
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_name}.py"

# Example usage
if __name__ == "__main__":
    # Test the function
    test_numbers = [2, 3, 4, 17, 25, 29, 97, 100]
    for num in test_numbers:
        result = is_prime(num)
        print(f"{num} is {'prime' if result else 'not prime'}")
    
    # Generate random filename
    filename = generate_random_filename()
    print(f"\nRandom filename: {filename}")