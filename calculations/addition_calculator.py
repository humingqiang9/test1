import random
import string


def generate_random_filename(extension='.py'):
    """Generates a random filename with the given extension."""
    random_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"{random_str}{extension}"


def add_two_numbers(a, b):
    """
    Adds two numbers together.

    Args:
        a (int or float): The first number.
        b (int or float): The second number.

    Returns:
        int or float: The sum of a and b.
    """
    return a + b


def main():
    # Example usage
    result = add_two_numbers(5, 3)
    print(f"The sum of 5 and 3 is: {result}")
    
    # Generate a random filename for the test file
    test_filename = generate_random_filename('_test.py')
    test_filepath = f"/workspace/calculations/{test_filename}"
    
    # Write the unit test to the random file
    with open(test_filepath, 'w') as f:
        f.write("import unittest\n")
        f.write("from " + __name__ + " import add_two_numbers\n\n")
        f.write("class TestAddTwoNumbers(unittest.TestCase):\n")
        f.write("    def test_positive_numbers(self):\n")
        f.write("        self.assertEqual(add_two_numbers(2, 3), 5)\n")
        f.write("        self.assertEqual(add_two_numbers(10, 20), 30)\n\n")
        f.write("    def test_negative_numbers(self):\n")
        f.write("        self.assertEqual(add_two_numbers(-2, -3), -5)\n")
        f.write("        self.assertEqual(add_two_numbers(-10, 5), -5)\n\n")
        f.write("    def test_mixed_numbers(self):\n")
        f.write("        self.assertEqual(add_two_numbers(-1, 1), 0)\n")
        f.write("        self.assertEqual(add_two_numbers(0, 0), 0)\n\n")
        f.write("    def test_float_numbers(self):\n")
        f.write("        self.assertAlmostEqual(add_two_numbers(2.5, 3.7), 6.2, places=1)\n")
        f.write("        self.assertAlmostEqual(add_two_numbers(-1.1, 1.1), 0.0, places=1)\n\n")
        f.write("if __name__ == '__main__':\n")
        f.write("    unittest.main()\n")
    
    print(f"Unit test saved to: {test_filepath}")


if __name__ == "__main__":
    main()