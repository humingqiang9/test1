#!/usr/bin/env python3
"""
Unit tests for sample_script.py
"""

import unittest
import sample_script

class TestSampleScript(unittest.TestCase):
    
    def test_add_numbers(self):
        """Test the add_numbers function."""
        self.assertEqual(sample_script.add_numbers(2, 3), 5)
        self.assertEqual(sample_script.add_numbers(-1, 1), 0)
        self.assertEqual(sample_script.add_numbers(0, 0), 0)

if __name__ == '__main__':
    unittest.main()