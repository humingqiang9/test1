#!/usr/bin/env python3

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

# Generate and print the first 10 Fibonacci numbers
if __name__ == "__main__":
    first_10_fibonacci = generate_fibonacci(10)
    print("First 10 Fibonacci numbers:")
    print(first_10_fibonacci)