import random
import string


def generate_random_filename(extension=".py"):
    """Generates a random filename with the given extension."""
    chars = string.ascii_lowercase + string.digits
    random_str = ''.join(random.choice(chars) for _ in range(8))
    return f"script_{random_str}{extension}"


def calculate_sum_of_squares(start, end):
    """Calculates the sum of squares of numbers from start to end (inclusive)."""
    return sum(i**2 for i in range(start, end + 1))


if __name__ == "__main__":
    # Calculate the sum of squares from 1 to 10
    result = calculate_sum_of_squares(1, 10)
    print(f"The sum of squares from 1 to 10 is: {result}")

    # Generate a random filename and save the script
    filename = generate_random_filename()
    with open(__file__, 'r') as source_file:
        script_content = source_file.read()

    with open(f"/workspace/python_scripts/{filename}", 'w') as target_file:
        target_file.write(script_content)

    print(f"This script has been copied to: /workspace/python_scripts/{filename}")
