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
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    
    if n == 0 or n == 1:
        return 1
    
    result = 1
    for i in range(2, n + 1):
        result *= i
    
    return result

# Generate a random filename and save the function to it
def save_to_random_file():
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    filename = f"/workspace/{random_name}.py"
    
    with open(filename, 'w') as f:
        f.write("def factorial(n):\n")
        f.write("    \"\"\"Calculate the factorial of a number.\"\"\"\n")
        f.write("    if n < 0:\n")
        f.write("        raise ValueError('Factorial is not defined for negative numbers')\n")
        f.write("    \n")
        f.write("    if n == 0 or n == 1:\n")
        f.write("        return 1\n")
        f.write("    \n")
        f.write("    result = 1\n")
        f.write("    for i in range(2, n + 1):\n")
        f.write("        result *= i\n")
        f.write("    \n")
        f.write("    return result\n")
    
    return filename

# Save the function to a random file
saved_file = save_to_random_file()
print(f"Factorial function saved to: {saved_file}")