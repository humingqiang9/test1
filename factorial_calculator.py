import random
import string

def factorial(n):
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

def save_factorial_to_file(n):
    """Calculate factorial and save it to a randomly named file"""
    fact = factorial(n)
    filename = generate_random_filename()
    
    with open(filename, 'w') as f:
        f.write(f"The factorial of {n} is: {fact}\n")
    
    print(f"Factorial of {n} ({fact}) has been saved to {filename}")
    return filename

# Example usage:
if __name__ == "__main__":
    number = int(input("Enter a number to calculate its factorial: "))
    save_factorial_to_file(number)