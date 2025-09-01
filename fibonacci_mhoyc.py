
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
