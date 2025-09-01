#!/usr/bin/env python3
"""
A Python script that reads a text file and prints its content.
"""

import sys
import os

def read_and_print_file(filename):
    """
    Reads a text file and prints its content.
    
    Args:
        filename (str): The name of the file to read.
    """
    try:
        # Check if file exists
        if not os.path.exists(filename):
            print(f"Error: File '{filename}' not found.")
            return
        
        # Read and print the file content
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
            print(content)
            
    except Exception as e:
        print(f"Error reading file: {e}")

def main():
    """Main function to handle command line arguments."""
    if len(sys.argv) != 2:
        print("Usage: python script.py <filename>")
        sys.exit(1)
    
    filename = sys.argv[1]
    read_and_print_file(filename)

if __name__ == "__main__":
    main()