def calculate_sum_of_squares(start, end):
    return sum(i**2 for i in range(start, end + 1))

# Example usage:
result = calculate_sum_of_squares(1, 10)
print(f'The sum of squares from 1 to 10 is: {result}')
