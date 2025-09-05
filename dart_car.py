import random
import string


class Dart:
    def __init__(self, make, year):
        self.make = make
        self.year = year

    def __str__(self):
        return f"Dart(make='{self.make}', year={self.year})"

    def __repr__(self):
        return self.__str__()


def generate_random_filename():
    # Generate a random string of 8 lowercase letters
    random_str = ''.join(random.choices(string.ascii_lowercase, k=8))
    return f"dart_class_{random_str}.py"


if __name__ == "__main__":
    # Example usage of the class
    my_car = Dart("Toyota", 2015)
    print(my_car)

    # Print a random filename (for demonstration)
    print(generate_random_filename())