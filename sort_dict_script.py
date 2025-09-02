import random
import string

def generate_random_filename(extension=".py"):
    """Generate a random filename with the given extension."""
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return random_name + extension

def sort_dict_by_values(input_dict, reverse=True):
    """Sort a dictionary by its values."""
    return dict(sorted(input_dict.items(), key=lambda item: item[1], reverse=reverse))

# Example dictionary
example_dict = {
    'apple': 5,
    'banana': 2,
    'cherry': 8,
    'date': 1,
    'elderberry': 9,
    'fig': 3
}

print("Original dictionary:")
print(example_dict)

# Sort the dictionary by values in descending order
sorted_dict = sort_dict_by_values(example_dict)

print("\nDictionary sorted by values (descending):")
print(sorted_dict)

# Generate a random filename
filename = generate_random_filename()
print(f"\nSaving to file: {filename}")

# Save the script to the randomly named file
with open(filename, 'w') as f:
    f.write("def sort_dict_by_values(input_dict, reverse=True):\n")
    f.write("    \"\"\"Sort a dictionary by its values.\"\"\"\n")
    f.write("    return dict(sorted(input_dict.items(), key=lambda item: item[1], reverse=reverse))\n\n")
    
    f.write("# Example usage\n")
    f.write("example_dict = {\n")
    f.write("    'apple': 5,\n")
    f.write("    'banana': 2,\n")
    f.write("    'cherry': 8,\n")
    f.write("    'date': 1,\n")
    f.write("    'elderberry': 9,\n")
    f.write("    'fig': 3\n")
    f.write("}\n\n")
    
    f.write("sorted_dict = sort_dict_by_values(example_dict)\n")
    f.write("print('Sorted dictionary:', sorted_dict)\n")

print("Script saved successfully!")