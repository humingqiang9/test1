import random
import string

def generate_random_filename(extension=".py"):
    """Generate a random filename with the given extension."""
    random_chars = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
    return f"script_{random_chars}{extension}"

def read_and_print_file(filename):
    """Reads a text file and prints its content."""
    try:
        with open(filename, 'r') as file:
            content = file.read()
            print(content)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except Exception as e:
        print(f"Error reading file: {e}")

if __name__ == "__main__":
    # For demonstration, we'll read the random_filename.txt that exists in the directory
    filename_to_read = "random_filename.txt"
    print(f"Reading content from {filename_to_read}:")
    read_and_print_file(filename_to_read)