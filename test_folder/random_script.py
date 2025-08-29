import os
import random
import string

def create_random_file():
    # Generate a random string for the filename
    random_str = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    filename = f"random_file_{random_str}.txt"
    
    # Ensure we are writing to the test_folder
    filepath = os.path.join("test_folder", filename)
    
    # Create the file with some sample content
    with open(filepath, 'w') as f:
        f.write(f"This is a randomly named file: {filename}\n")
        f.write("It was created by the Python script.\n")
    
    print(f"File created: {filepath}")

if __name__ == "__main__":
    create_random_file()