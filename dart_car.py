import random
import string


class Dart:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def __str__(self):
        return f"Dart(brand='{self.brand}', year={self.year})"


def generate_random_filename(extension=".py"):
    """Generates a random filename with the given extension."""
    random_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_str}{extension}"


# Example usage
if __name__ == "__main__":
    my_car = Dart("Toyota", 2020)
    print(my_car)

    # Generate a random filename
    filename = generate_random_filename()
    print(f"Random filename: {filename}")