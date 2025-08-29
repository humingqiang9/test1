#!/usr/bin/env python3
"""
Script to read a text file and print its contents to stdout.
"""

import sys
import random
import string


def generate_random_filename(extension=".py"):
    """Generate a random filename with the specified extension."""
    chars = string.ascii_lowercase + string.digits
    random_name = ''.join(random.choice(chars) for _ in range(10))
    return random_name + extension


def read_and_print_file(filename):
    """Read the content of a file and print it."""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
            print(content)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except Exception as e:
        print(f"Error reading file: {e}")


def main():
    if len(sys.argv) != 2:
        print("Usage: python script.py <filename>")
        sys.exit(1)
    
    filename = sys.argv[1]
    read_and_print_file(filename)
    
    # Generate and print a random filename for demonstration
    random_name = generate_random_filename()
    print(f"\nRandom filename generated: {random_name}")


if __name__ == "__main__":
    main()