import shutil
import sys
import os

def copy_file(src, dst):
    """
    Copies a file from src to dst.
    """
    try:
        # Ensure the destination directory exists
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        
        # Perform the file copy
        shutil.copy2(src, dst)
        print(f"File copied successfully from '{src}' to '{dst}'")
    except Exception as e:
        print(f"Error copying file: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python copy_file.py <source_file> <destination_file>")
        sys.exit(1)

    source_file = sys.argv[1]
    destination_file = sys.argv[2]

    copy_file(source_file, destination_file)