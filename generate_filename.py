import random
import string


def generate_random_filename():
    """Generates a random filename with a .py extension."""
    random_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_str}.py"


# Generate a random filename
filename = generate_random_filename()
print(f"Generated filename: {filename}")