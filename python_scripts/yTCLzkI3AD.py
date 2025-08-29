def sum_of_squares(n):
    """Calculates the sum of squares from 1 to n."""
    return sum(i**2 for i in range(1, n + 1))

# Calculate the sum of squares from 1 to 10
result = sum_of_squares(10)
print(f"The sum of squares from 1 to 10 is: {result}")