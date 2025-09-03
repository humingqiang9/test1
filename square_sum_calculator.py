import random
import string

def generate_random_filename(extension='.py'):
    """Generates a random filename with the given extension."""
    random_str = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    return f"script_{random_str}{extension}"

def calculate_sum_of_squares(start, end):
    """Calculates the sum of squares of numbers from start to end (inclusive)."""
    return sum(i**2 for i in range(start, end + 1))

if __name__ == "__main__":
    # Calculate the sum of squares from 1 to 10
    result = calculate_sum_of_squares(1, 10)
    print(f"The sum of squares from 1 to 10 is: {result}")

    # Generate a random filename
    filename = generate_random_filename()
    print(f"Saving code to: {filename}")

    # Save the core calculation function to the file
    with open(filename, 'w') as f:
        f.write("def calculate_sum_of_squares(start, end):\n")
        f.write("    \"\"\"Calculates the sum of squares of numbers from start to end (inclusive).\"\"\"\n")
        f.write("    return sum(i**2 for i in range(start, end + 1))\n\n")
        f.write("# Example usage:\n")
        f.write("result = calculate_sum_of_squares(1, 10)\n")
        f.write("print(f'The sum of squares from 1 to 10 is: {result}')\n")
