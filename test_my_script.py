#!/usr/bin/env python3
"""
Unit tests for my_script.py
"""

import my_script

def test_greet():
    """Test the greet function."""
    assert my_script.greet("Alice") == "Hello, Alice!"
    assert my_script.greet("") == "Hello, !"

if __name__ == "__main__":
    test_greet()
    print("All tests passed!")