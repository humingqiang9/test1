#!/usr/bin/env python3
import os
import random
import string

def get_largest_file(directory):
    """
    Find the largest file in the given directory.
    
    Args:
        directory (str): Path to the directory to search
        
    Returns:
        tuple: (file_path, file_size) of the largest file
    """
    largest_file = None
    largest_size = -1
    
    # Walk through all files in the directory
    for root, dirs, files in os.walk(directory):
        for file in files:
            file_path = os.path.join(root, file)
            try:
                # Get the file size
                file_size = os.path.getsize(file_path)
                # Update if this file is larger
                if file_size > largest_size:
                    largest_size = file_size
                    largest_file = file_path
            except OSError:
                # Skip files that can't be accessed
                continue
                
    return largest_file, largest_size

def generate_random_filename(extension=".txt"):
    """
    Generate a random filename with the given extension.
    
    Args:
        extension (str): File extension to use
        
    Returns:
        str: Random filename
    """
    # Generate a random string of 10 characters
    random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
    return f"{random_string}{extension}"

def main():
    # Get the current directory
    current_dir = os.getcwd()
    print(f"Searching in directory: {current_dir}")
    
    # Find the largest file
    largest_file, file_size = get_largest_file(current_dir)
    
    if largest_file:
        # Format the file size for readability
        size_in_kb = file_size / 1024
        size_in_mb = file_size / (1024 * 1024)
        
        if size_in_mb >= 1:
            size_str = f"{size_in_mb:.2f} MB"
        elif size_in_kb >= 1:
            size_str = f"{size_in_kb:.2f} KB"
        else:
            size_str = f"{file_size} bytes"
        
        # Generate a random filename
        output_filename = generate_random_filename(".txt")
        
        # Save information about the largest file
        with open(output_filename, 'w') as f:
            f.write(f"Largest file found: {largest_file}\n")
            f.write(f"File size: {size_str} ({file_size} bytes)\n")
            f.write(f"Directory searched: {current_dir}\n")
        
        print(f"Information saved to: {output_filename}")
        print(f"Largest file: {largest_file}")
        print(f"Size: {size_str}")
    else:
        print("No files found in the directory.")

if __name__ == "__main__":
    main()