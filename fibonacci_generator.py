import random
import string

def generate_fibonacci(n):
    """Generate the first n Fibonacci numbers"""
    fib_sequence = []
    a, b = 0, 1
    for _ in range(n):
        fib_sequence.append(a)
        a, b = b, a + b
    return fib_sequence

def save_fibonacci_code():
    """Save the Fibonacci generation code to a randomly named file"""
    # Generate random filename
    random_filename = ''.join(random.choices(string.ascii_lowercase, k=8)) + '.py'
    
    # The code to be saved
    code = '''
def fibonacci(n):
    """Generate the first n Fibonacci numbers"""
    fib_sequence = []
    a, b = 0, 1
    for _ in range(n):
        fib_sequence.append(a)
        a, b = b, a + b
    return fib_sequence

# Generate and print the first 10 Fibonacci numbers
if __name__ == "__main__":
    result = fibonacci(10)
    print("First 10 Fibonacci numbers:", result)
'''
    
    # Save to file
    with open(random_filename, 'w') as f:
        f.write(code)
    
    print(f"Code saved to {random_filename}")
    return random_filename

# Execute the function
if __name__ == "__main__":
    filename = save_fibonacci_code()
    print(f"File created: {filename}")