import sys
import random
import string

def generate_random_filename(extension=".py"):
    """Generate a random filename with the given extension."""
    chars = string.ascii_lowercase + string.digits
    filename = ''.join(random.choice(chars) for _ in range(10))
    return filename + extension

def read_and_print_file(filepath):
    """Read and print the content of a text file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            content = file.read()
            print(content)
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.")
    except Exception as e:
        print(f"Error reading file: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python script.py <filename>")
        sys.exit(1)
    
    filename = sys.argv[1]
    read_and_print_file(filename)