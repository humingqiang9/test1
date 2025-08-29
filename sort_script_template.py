import random

def generate_random_filename(extension=".py"):
    """Generates a random filename with the given extension."""
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    filename = ''.join(random.choice(chars) for _ in range(10))
    return filename + extension

def sort_numbers(numbers):
    """Sorts a list of numbers in ascending order."""
    return sorted(numbers)

if __name__ == "__main__":
    # Example list of numbers
    numbers = [64, 34, 25, 12, 22, 11, 90, 5]
    print("Original list:", numbers)
    
    sorted_numbers = sort_numbers(numbers)
    print("Sorted list:", sorted_numbers)
    
    # Generate a random filename
    filename = generate_random_filename()
    print(f"Saving script as: {filename}")
    
    # Save a copy of the script itself (this file) to the new filename
    with open(__file__, 'r') as f_in, open(filename, 'w') as f_out:
        f_out.write(f_in.read())