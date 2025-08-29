import unittest
from add_function import add

class TestAddFunction(unittest.TestCase):
    """Unit tests for the add function."""
    
    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(10, 5), 15)
    
    def test_add_negative_numbers(self):
        """Test adding negative numbers."""
        self.assertEqual(add(-2, -3), -5)
        self.assertEqual(add(-10, -5), -15)
    
    def test_add_positive_and_negative(self):
        """Test adding a positive and a negative number."""
        self.assertEqual(add(5, -3), 2)
        self.assertEqual(add(-5, 3), -2)
    
    def test_add_zero(self):
        """Test adding zero."""
        self.assertEqual(add(0, 5), 5)
        self.assertEqual(add(-3, 0), -3)
        self.assertEqual(add(0, 0), 0)
    
    def test_add_floats(self):
        """Test adding floating point numbers."""
        self.assertAlmostEqual(add(2.5, 3.7), 6.2, places=1)
        self.assertAlmostEqual(add(-1.1, 1.1), 0.0, places=1)

if __name__ == '__main__':
    unittest.main()