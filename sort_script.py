import random
import string

def generate_random_filename(extension=".py"):
    """Generates a random filename with the given extension."""
    chars = string.ascii_lowercase + string.digits
    random_str = ''.join(random.choice(chars) for _ in range(8))
    return random_str + extension

def sort_numbers_and_save(numbers):
    """Sorts a list of numbers and saves the script to a file with a random name."""
    # Sort the numbers
    sorted_numbers = sorted(numbers)
    
    # Generate a random filename
    filename = generate_random_filename()
    
    # Create the script content
    script_content = f"""# Script to sort a list of numbers
# Original list: {numbers}
# Sorted list: {sorted_numbers}

numbers = {numbers}
sorted_numbers = sorted(numbers)
print("Original list:", numbers)
print("Sorted list:", sorted_numbers)
"""
    
    # Write the script to the file
    with open(filename, 'w') as f:
        f.write(script_content)
        
    print(f"Script saved to '{filename}'")
    return filename

# Example usage
my_numbers = [5, 2, 8, 1, 9, 3]
saved_filename = sort_numbers_and_save(my_numbers)