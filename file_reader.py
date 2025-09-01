import random
import string

def generate_random_filename(length=10):
    """Generate a random filename with .py extension"""
    letters = string.ascii_lowercase
    random_name = ''.join(random.choice(letters) for _ in range(length))
    return random_name + ".py"

def read_and_print_file(filename):
    """Reads a text file and prints its content"""
    try:
        with open(filename, 'r') as file:
            content = file.read()
            print(content)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except Exception as e:
        print(f"Error reading file: {e}")

def main():
    # Generate a random filename for our script
    script_filename = generate_random_filename()
    print(f"Script will be saved as: {script_filename}")
    
    # For demonstration, let's create a sample text file to read
    sample_filename = "sample.txt"
    with open(sample_filename, 'w') as f:
        f.write("This is a sample text file.\n")
        f.write("It contains multiple lines.\n")
        f.write("Our Python script will read and print this content.\n")
    
    print(f"\nReading and printing content of '{sample_filename}':")
    read_and_print_file(sample_filename)

if __name__ == "__main__":
    main()