#!/usr/bin/env python3
"""
Script to find the largest file in a directory and save information about it to a randomly named file.
Usage: python3 test_afhjalxfwx.py [directory_path]
If no directory is specified, it will search the current directory.
"""
import os
import sys

def find_largest_file(directory):
    """
    Finds the largest file in the specified directory.
    
    Args:
        directory (str): Path to the directory to search.
        
    Returns:
        tuple: A tuple containing (file_path, file_size) of the largest file.
               Returns (None, 0) if no files are found.
    """
    largest_file = None
    largest_size = 0
    
    try:
        # Walk through all files in the directory
        for root, dirs, files in os.walk(directory):
            for file in files:
                file_path = os.path.join(root, file)
                try:
                    # Get file size
                    file_size = os.path.getsize(file_path)
                    # Update largest file if current file is larger
                    if file_size > largest_size:
                        largest_size = file_size
                        largest_file = file_path
                except (OSError, FileNotFoundError):
                    # Skip files that can't be accessed
                    continue
    except Exception as e:
        print(f"Error accessing directory: {e}")
        return None, 0
    
    return largest_file, largest_size

def main():
    # Use the current directory if no argument is provided
    directory = sys.argv[1] if len(sys.argv) > 1 else "."
    
    if not os.path.isdir(directory):
        print(f"Error: {directory} is not a valid directory.")
        sys.exit(1)
    
    largest_file, largest_size = find_largest_file(directory)
    
    if largest_file:
        # Create a report with the information
        report = f"Largest file in '{directory}':\n"
        report += f"File: {largest_file}\n"
        report += f"Size: {largest_size} bytes\n"
        
        # Save to a random filename
        import random
        import string
        
        random_filename = "largest_file_report_" + ''.join(random.choices(string.ascii_lowercase + string.digits, k=8)) + ".txt"
        
        with open(random_filename, "w") as f:
            f.write(report)
        
        print(f"Report saved to: {random_filename}")
        print(report)
    else:
        print("No files found in the directory.")

if __name__ == "__main__":
    main()