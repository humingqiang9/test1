import random

def generate_fibonacci(n):
    """Generate the first n Fibonacci numbers"""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fib_sequence = [0, 1]
    for i in range(2, n):
        next_fib = fib_sequence[i-1] + fib_sequence[i-2]
        fib_sequence.append(next_fib)
    
    return fib_sequence

# Generate first 10 Fibonacci numbers
fibonacci_numbers = generate_fibonacci(10)
print("First 10 Fibonacci numbers:")
print(fibonacci_numbers)

# Save to a randomly named file
filename = f"fibonacci_{random.randint(1000, 9999)}.py"
with open(filename, 'w') as f:
    f.write("def generate_fibonacci(n):\n")
    f.write("    if n <= 0:\n")
    f.write("        return []\n")
    f.write("    elif n == 1:\n")
    f.write("        return [0]\n")
    f.write("    elif n == 2:\n")
    f.write("        return [0, 1]\n")
    f.write("    fib_sequence = [0, 1]\n")
    f.write("    for i in range(2, n):\n")
    f.write("        next_fib = fib_sequence[i-1] + fib_sequence[i-2]\n")
    f.write("        fib_sequence.append(next_fib)\n")
    f.write("    return fib_sequence\n\n")
    f.write("fibonacci_numbers = generate_fibonacci(10)\n")
    f.write("print('First 10 Fibonacci numbers:')\n")
    f.write("print(fibonacci_numbers)\n")

print(f"Code saved to {filename}")