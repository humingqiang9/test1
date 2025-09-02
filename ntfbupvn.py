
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
