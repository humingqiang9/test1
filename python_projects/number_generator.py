import random
import string
import os

def generate_random_filename(extension=".py"):
    """Generates a random filename with the given extension."""
    letters = string.ascii_lowercase
    random_name = ''.join(random.choice(letters) for i in range(8))
    return random_name + extension

def generate_and_save_script():
    """Generates the Python script and saves it to a randomly named file."""
    # The code for the script we want to generate
    script_code = '''import random

# Generate a random number between 1 and 100
random_number = random.randint(1, 100)
print(f"The generated random number is: {random_number}")
'''

    # Generate a random filename
    filename = generate_random_filename()
    filepath = os.path.join("/workspace/python_projects", filename)
    
    # Save the script code to the file
    with open(filepath, 'w') as f:
        f.write(script_code)
        
    print(f"Script saved to: {filepath}")
    return filepath

if __name__ == "__main__":
    generate_and_save_script()