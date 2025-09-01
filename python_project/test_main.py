#!/usr/bin/env python3
import unittest
from main import greet

class TestMain(unittest.TestCase):
    def test_greet(self):
        """Test the greet function."""
        self.assertEqual(greet("World"), "Hello, World!")
        self.assertEqual(greet("Alice"), "Hello, Alice!")

if __name__ == '__main__':
    unittest.main()