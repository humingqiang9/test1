#!/usr/bin/env python3
import os
import random
import string

def get_largest_file(directory="."):
    """
    Find the largest file in the given directory.
    
    Args:
        directory (str): Path to the directory to search. Defaults to current directory.
        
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
                file_size = os.path.getsize(file_path)
                if file_size > largest_size:
                    largest_size = file_size
                    largest_file = file_path
            except OSError:
                # Skip files that can't be accessed
                continue
                
    return largest_file, largest_size

def generate_random_filename(length=10):
    """
    Generate a random filename with .txt extension.
    
    Args:
        length (int): Length of the random part of the filename
        
    Returns:
        str: Random filename
    """
    chars = string.ascii_lowercase + string.digits
    random_string = ''.join(random.choice(chars) for _ in range(length))
    return f"{random_string}.txt"

def main():
    # Find the largest file in the current directory
    largest_file, file_size = get_largest_file()
    
    if largest_file:
        # Generate a random filename for output
        output_filename = generate_random_filename()
        
        # Write the result to the file
        with open(output_filename, 'w') as f:
            f.write(f"Largest file: {largest_file}\n")
            f.write(f"Size: {file_size} bytes\n")
            
        print(f"Result saved to {output_filename}")
        print(f"Largest file: {largest_file} ({file_size} bytes)")
    else:
        print("No files found in the directory.")

if __name__ == "__main__":
    main()