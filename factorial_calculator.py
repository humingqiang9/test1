import random
import string

def calculate_factorial(n):
    """Calculate the factorial of a number n"""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def save_factorial_to_random_file(number):
    """Calculate factorial of a number and save it to a randomly named file"""
    # Calculate factorial
    factorial_result = calculate_factorial(number)
    
    # Generate a random filename
    random_filename = ''.join(random.choices(string.ascii_letters + string.digits, k=10)) + '.txt'
    
    # Save to file
    with open(random_filename, 'w') as f:
        f.write(f"The factorial of {number} is: {factorial_result}\n")
    
    return random_filename, factorial_result

# Example usage
if __name__ == "__main__":
    number = 5
    filename, result = save_factorial_to_random_file(number)
    print(f"Factorial of {number} is {result} and has been saved to {filename}")