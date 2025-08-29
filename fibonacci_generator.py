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
    """Save the fibonacci generator code to a randomly named file"""
    # Generate a random filename
    random_filename = "fibonacci_" + ''.join(random.choices(string.ascii_lowercase, k=5)) + ".py"
    
    # The code to be saved
    code = '''
def fibonacci(n):
    """Generate the first n Fibonacci numbers"""
    sequence = []
    a, b = 0, 1
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    return sequence

# Generate and print the first 10 Fibonacci numbers
if __name__ == "__main__":
    fib_numbers = fibonacci(10)
    print("First 10 Fibonacci numbers:", fib_numbers)
'''
    
    # Save the code to the random file
    with open(random_filename, 'w') as f:
        f.write(code)
    
    print(f"Code saved to {random_filename}")
    return random_filename

# Execute the function
filename = save_fibonacci_code()
print(f"Fibonacci code saved to: {filename}")