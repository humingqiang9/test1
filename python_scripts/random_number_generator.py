import random
import string

def generate_random_filename(length=10):
    """Generate a random filename with .py extension"""
    letters = string.ascii_lowercase
    random_name = ''.join(random.choice(letters) for _ in range(length))
    return random_name + ".py"

def generate_random_number():
    """Generate a random number between 1 and 100"""
    return random.randint(1, 100)

def create_python_program():
    """Create a Python program file with random name and random number generation code"""
    # Generate random filename
    filename = generate_random_filename()
    
    # Define the program content
    program_content = '''import random

def generate_random_number():
    """Generate and return a random number between 1 and 100"""
    return random.randint(1, 100)

# Generate and print the random number
random_number = generate_random_number()
print(f"The generated random number is: {random_number}")
'''
    
    # Save the program to the file
    with open(filename, 'w') as file:
        file.write(program_content)
    
    print(f"Program saved to {filename}")
    print(f"Generated number was: {generate_random_number()}")
    
    return filename

if __name__ == "__main__":
    create_python_program()