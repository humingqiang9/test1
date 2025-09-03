import random
import string

def calculate_factorial(n):
    """Calculate the factorial of a number"""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def generate_random_filename():
    """Generate a random filename with .txt extension"""
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_name}.txt"

def save_factorial_to_file(number):
    """Calculate factorial and save it to a randomly named file"""
    factorial_result = calculate_factorial(number)
    filename = generate_random_filename()
    
    with open(filename, 'w') as file:
        file.write(f"The factorial of {number} is: {factorial_result}\n")
    
    print(f"Factorial of {number} ({factorial_result}) has been saved to {filename}")
    return filename

# Example usage:
if __name__ == "__main__":
    # Save factorial of 5 to a file
    save_factorial_to_file(5)