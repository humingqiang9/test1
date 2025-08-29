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
        tuple: (filename, file_size) of the largest file
    """
    largest_file = None
    largest_size = -1
    
    # Iterate through all items in the directory
    for filename in os.listdir(directory):
        filepath = os.path.join(directory, filename)
        
        # Check if it's a file (not a directory)
        if os.path.isfile(filepath):
            file_size = os.path.getsize(filepath)
            
            # Update if this file is larger than the current largest
            if file_size > largest_size:
                largest_size = file_size
                largest_file = filename
                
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
    current_directory = "."
    
    # Find the largest file
    filename, size = get_largest_file(current_directory)
    
    if filename:
        # Generate a random filename
        output_filename = generate_random_filename()
        
        # Write information about the largest file to the random file
        with open(output_filename, 'w') as f:
            f.write(f"Largest file in '{current_directory}' directory:\n")
            f.write(f"Filename: {filename}\n")
            f.write(f"Size: {size} bytes\n")
            
        print(f"Information about the largest file saved to: {output_filename}")
    else:
        print("No files found in the directory.")

if __name__ == "__main__":
    main()