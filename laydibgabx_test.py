import unittest
from add_function import add_numbers

class TestAddNumbers(unittest.TestCase):
    
    def test_positive_numbers(self):
        """Test adding two positive numbers."""
        result = add_numbers(3, 5)
        self.assertEqual(result, 8)
    
    def test_negative_numbers(self):
        """Test adding two negative numbers."""
        result = add_numbers(-3, -5)
        self.assertEqual(result, -8)
    
    def test_mixed_numbers(self):
        """Test adding a positive and a negative number."""
        result = add_numbers(10, -3)
        self.assertEqual(result, 7)
    
    def test_zero(self):
        """Test adding zeros."""
        result = add_numbers(0, 0)
        self.assertEqual(result, 0)
        
    def test_float_numbers(self):
        """Test adding floating point numbers."""
        result = add_numbers(2.5, 3.7)
        self.assertAlmostEqual(result, 6.2, places=1)

if __name__ == '__main__':
    unittest.main()