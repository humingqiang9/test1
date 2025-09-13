from ucakpfhrkx import factorial

# Test cases
test_cases = [0, 1, 5, 10]

for num in test_cases:
    result = factorial(num)
    print(f"The factorial of {num} is {result}")

# Test negative number (should raise an exception)
try:
    factorial(-1)
except ValueError as e:
    print(f"Error: {e}")