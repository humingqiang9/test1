import random
import string

def generate_random_filename():
  """Generates a random filename with a .py extension."""
  letters = string.ascii_lowercase
  random_string = ''.join(random.choice(letters) for i in range(8))
  return f"{random_string}.py"

def sum_1_to_100():
  """Calculates the sum of integers from 1 to 100."""
  # Using the formula for the sum of an arithmetic series: n * (n + 1) / 2
  # where n is the last number in the series.
  n = 100
  return n * (n + 1) // 2

# Generate a random filename
filename = generate_random_filename()
print(f"Random filename generated: {filename}")

# Write the function to the file
with open(filename, 'w') as f:
  f.write("def sum_1_to_100():\n")
  f.write("  \"\"\"Calculates the sum of integers from 1 to 100.\"\"\"\n")
  f.write("  # Using the formula for the sum of an arithmetic series: n * (n + 1) / 2\n")
  f.write("  # where n is the last number in the series.\n")
  f.write("  n = 100\n")
  f.write("  return n * (n + 1) // 2\n\n")
  f.write("print(f'The sum of numbers from 1 to 100 is: {sum_1_to_100()}')\n")

print(f"Function saved to {filename}")