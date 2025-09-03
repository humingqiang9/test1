def sum_1_to_100():
  """Calculates the sum of integers from 1 to 100."""
  # Using the formula for the sum of an arithmetic series: n * (n + 1) / 2
  # where n is the last number in the series.
  n = 100
  return n * (n + 1) // 2

print(f'The sum of numbers from 1 to 100 is: {sum_1_to_100()}')
