import random
import string

def factorial(n):
    """
    Calculate the factorial of a number.
    
    Args:
        n (int): A non-negative integer
        
    Returns:
        int: The factorial of n
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def save_factorial_to_random_file(number):
    """
    Calculate the factorial of a number and save it to a randomly named file.
    
    Args:
        number (int): The number to calculate factorial for
        
    Returns:
        str: The name of the file where the result was saved
    """
    # Calculate factorial
    result = factorial(number)
    
    # Generate a random filename
    random_filename = ''.join(random.choices(string.ascii_letters + string.digits, k=10)) + '.txt'
    
    # Save the result to the file
    with open(random_filename, 'w') as file:
        file.write(f"The factorial of {number} is: {result}\n")
    
    return random_filename

# Example usage
if __name__ == "__main__":
    num = 5
    filename = save_factorial_to_random_file(num)
    print(f"Factorial of {num} saved to {filename}")