import unittest
import random

def add_numbers(a, b):
    """Function to add two numbers."""
    return a + b

class TestAddNumbers(unittest.TestCase):
    
    def test_positive_numbers(self):
        """Test adding two positive numbers."""
        self.assertEqual(add_numbers(2, 3), 5)
        self.assertEqual(add_numbers(10, 20), 30)
    
    def test_negative_numbers(self):
        """Test adding negative numbers."""
        self.assertEqual(add_numbers(-2, -3), -5)
        self.assertEqual(add_numbers(-10, 5), -5)
    
    def test_zero(self):
        """Test adding with zero."""
        self.assertEqual(add_numbers(0, 5), 5)
        self.assertEqual(add_numbers(0, 0), 0)
    
    def test_float_numbers(self):
        """Test adding floating point numbers."""
        result = add_numbers(2.5, 3.7)
        self.assertAlmostEqual(result, 6.2, places=1)
    
    def test_large_numbers(self):
        """Test adding large numbers."""
        self.assertEqual(add_numbers(1000000, 2000000), 3000000)

if __name__ == '__main__':
    unittest.main()