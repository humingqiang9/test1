#!/usr/bin/env python3
import unittest
import sys
import os

# Add the parent directory to the path so we can import my_script
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import my_script

class TestMyScript(unittest.TestCase):
    
    def test_main_output(self):
        # Capture the output of the main function
        import io
        from contextlib import redirect_stdout
        
        f = io.StringIO()
        with redirect_stdout(f):
            my_script.main()
        output = f.getvalue()
        
        self.assertEqual(output, "Hello from my_script.py!\n")

if __name__ == "__main__":
    unittest.main()