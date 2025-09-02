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
    'apple': 42,
    'banana': 15,
    'cherry': 78,
    'date': 23,
    'elderberry': 5,
    'fig': 99,
    'grape': 34
}

print("Original dictionary:")
print(example_dict)

# Sort the dictionary by values in descending order
sorted_dict = sort_dict_by_values_desc(example_dict)

print("\nSorted dictionary (by values, descending):")
print(sorted_dict)

# Generate a random filename
filename = generate_random_filename(".py")

# Save the script to the random filename
with open(filename, 'w') as f:
    f.write("import random\n")
    f.write("import string\n\n")
    f.write("def sort_dict_by_values_desc(input_dict):\n")
    f.write("    \"\"\"Sort a dictionary by its values in descending order.\"\"\"\n")
    f.write("    return dict(sorted(input_dict.items(), key=lambda item: item[1], reverse=True))\n\n")
    f.write("# Example dictionary\n")
    f.write("example_dict = {\n")
    f.write("    'apple': 42,\n")
    f.write("    'banana': 15,\n")
    f.write("    'cherry': 78,\n")
    f.write("    'date': 23,\n")
    f.write("    'elderberry': 5,\n")
    f.write("    'fig': 99,\n")
    f.write("    'grape': 34\n")
    f.write("}\n\n")
    f.write("print('Original dictionary:')\n")
    f.write("print(example_dict)\n\n")
    f.write("# Sort the dictionary by values in descending order\n")
    f.write("sorted_dict = sort_dict_by_values_desc(example_dict)\n\n")
    f.write("print('Sorted dictionary (by values, descending):')\n")
    f.write("print(sorted_dict)\n")

print(f"\nScript saved to {filename}")