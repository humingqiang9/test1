#!/usr/bin/env python3
"""
Script to read a text file and print its contents.
"""

import random
import string
import sys
import os

def generate_random_filename(extension=".py"):
    """Generate a random filename with the given extension."""
    chars = string.ascii_lowercase + string.digits
    random_name = ''.join(random.choice(chars) for _ in range(10))
    return f"script_{random_name}{extension}"

def read_and_print_file(filename):
    """Read and print the contents of a file."""
    try:
        with open(filename, 'r') as file:
            content = file.read()
            print(f"Contents of {filename}:")
            print(content)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except Exception as e:
        print(f"Error reading file: {e}")

def main():
    # For demonstration, we'll create a sample text file first
    sample_text = """This is a sample text file.
It contains multiple lines.
The Python script will read and display this content.
"""
    
    # Create a sample text file to read
    sample_filename = "sample_text.txt"
    with open(sample_filename, 'w') as f:
        f.write(sample_text)
    
    print("Sample text file created.")
    
    # Read and print the content
    read_and_print_file(sample_filename)
    
    # Generate a random filename for this script
    random_name = generate_random_filename()
    print(f"\nThis script will be saved as: {random_name}")
    
    # Save this script to the random filename
    try:
        with open(__file__, 'r') as current_file:
            script_content = current_file.read()
        
        with open(random_name, 'w') as new_file:
            new_file.write(script_content)
        
        print(f"Script successfully saved as {random_name}")
    except Exception as e:
        print(f"Error saving script: {e}")

if __name__ == "__main__":
    main()