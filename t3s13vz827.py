import random
import string

def generate_random_filename(extension=".py"):
    """Generate a random filename with the given extension."""
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return random_name + extension

def sort_dict_by_values_desc(input_dict):
    """Sort a dictionary by its values in descending order."""
    return dict(sorted(input_dict.items(), key=lambda item: item[1], reverse=True))

# Example dictionary
example_dict = {
    'apple': 5,
    'banana': 2,
    'cherry': 8,
    'date': 1,
    'elderberry': 9,
    'fig': 3
}

# Sort the dictionary by values in descending order
sorted_dict = sort_dict_by_values_desc(example_dict)

# Print the results
print("Original dictionary:")
print(example_dict)
print("\nSorted dictionary (by values, descending):")
print(sorted_dict)

# Generate a random filename
filename = generate_random_filename(".py")
print(f"\nThis script will be saved as: {filename}")