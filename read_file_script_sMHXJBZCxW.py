#!/usr/bin/env python3
import sys
import random
import string

def generate_random_filename():
    """Generate a random filename with .py extension"""
    random_chars = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"read_file_script_{random_chars}.py"

def read_and_print_file(filename):
    """Reads a text file and prints its content"""
    try:
        with open(filename, 'r') as file:
            content = file.read()
            print(f"Content of {filename}:")
            print(content)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except Exception as e:
        print(f"Error reading file: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python script.py <filename>")
        sys.exit(1)
    
    filename = sys.argv[1]
    read_and_print_file(filename)