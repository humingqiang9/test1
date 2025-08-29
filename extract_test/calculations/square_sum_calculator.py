import random
import string


def generate_random_filename(extension='.py'):
    """Generates a random filename with the given extension."""
    random_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"{random_str}{extension}"


def calculate_sum_of_squares(start, end):
    """
    Calculates the sum of squares of numbers from start to end (inclusive).

    Args:
        start (int): The starting number.
        end (int): The ending number.

    Returns:
        int: The sum of squares.
    """
    return sum(i**2 for i in range(start, end + 1))


def main():
    # Calculate the sum of squares from 1 to 10
    result = calculate_sum_of_squares(1, 10)
    print(f"The sum of squares from 1 to 10 is: {result}")

    # Generate a random filename
    filename = generate_random_filename()
    filepath = f"/workspace/calculations/{filename}"

    # Write the function code to the random file
    with open(filepath, 'w') as f:
        f.write("def calculate_sum_of_squares(start, end):\n")
        f.write("    return sum(i**2 for i in range(start, end + 1))\n\n")
        f.write("# Example usage:\n")
        f.write("result = calculate_sum_of_squares(1, 10)\n")
        f.write("print(f'The sum of squares from 1 to 10 is: {result}')\n")

    print(f"Code saved to: {filepath}")


if __name__ == "__main__":
    main()