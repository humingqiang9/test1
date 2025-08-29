#!/usr/bin/env python3
"""
Script to find the largest file in a given directory and save its information
to a file with a random name.
"""

import os
import random
import string
import sys

def get_largest_file(directory_path):
    """
    Find the largest file in the given directory.
    
    Args:
        directory_path (str): Path to the directory to search
        
    Returns:
        tuple: (file_path, file_size) of the largest file, or (None, 0) if no files found
    """
    largest_file = None
    largest_size = 0
    
    # Walk through all files in the directory
    for root, dirs, files in os.walk(directory_path):
        for file in files:
            file_path = os.path.join(root, file)
            try:
                # Get file size
                file_size = os.path.getsize(file_path)
                # Update largest if this file is bigger
                if file_size > largest_size:
                    largest_size = file_size
                    largest_file = file_path
            except OSError:
                # Skip files that can't be accessed
                continue
                
    return (largest_file, largest_size)

def generate_random_filename(length=10, extension='.txt'):
    """
    Generate a random filename.
    
    Args:
        length (int): Length of the random part of the filename
        extension (str): File extension
        
    Returns:
        str: Random filename
    """
    chars = string.ascii_lowercase + string.digits
    random_part = ''.join(random.choice(chars) for _ in range(length))
    return f"largest_file_info_{random_part}{extension}"

def main():
    # Get directory from command line argument or use current directory
    if len(sys.argv) > 1:
        directory = sys.argv[1]
    else:
        directory = '.'
    
    # Check if directory exists
    if not os.path.isdir(directory):
        print(f"Error: {directory} is not a valid directory")
        sys.exit(1)
    
    # Find the largest file
    largest_file, largest_size = get_largest_file(directory)
    
    if largest_file is None:
        print("No files found in the directory")
        return
    
    # Generate random filename
    output_filename = generate_random_filename()
    
    # Save information to the random file
    try:
        with open(output_filename, 'w') as f:
            f.write(f"Largest file information:\n")
            f.write(f"File path: {largest_file}\n")
            f.write(f"File size: {largest_size} bytes\n")
            f.write(f"File size: {largest_size / (1024*1024):.2f} MB\n")
        
        print(f"Information about the largest file saved to: {output_filename}")
        print(f"File path: {largest_file}")
        print(f"File size: {largest_size} bytes ({largest_size / (1024*1024):.2f} MB)")
    except IOError as e:
        print(f"Error writing to file: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()