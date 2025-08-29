import unittest
from math_operations import add_two_numbers

class TestAddTwoNumbers(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(add_two_numbers(2, 3), 5)
        self.assertEqual(add_two_numbers(10, 20), 30)

    def test_negative_numbers(self):
        self.assertEqual(add_two_numbers(-2, -3), -5)
        self.assertEqual(add_two_numbers(-10, 5), -5)

    def test_mixed_numbers(self):
        self.assertEqual(add_two_numbers(-1, 1), 0)
        self.assertEqual(add_two_numbers(0, 0), 0)

    def test_float_numbers(self):
        self.assertAlmostEqual(add_two_numbers(2.5, 3.7), 6.2, places=1)
        self.assertAlmostEqual(add_two_numbers(-1.1, 1.1), 0.0, places=1)

if __name__ == '__main__':
    unittest.main()
