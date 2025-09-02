import random
import string
import json

def generate_random_filename(extension=".txt"):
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
    'fig': 33
}

# Sort the dictionary by values in descending order
sorted_dict = sort_dict_by_values_desc(example_dict)

# Generate a random filename
filename = generate_random_filename(".json")

# Save the sorted dictionary to the file
with open(filename, 'w') as f:
    json.dump(sorted_dict, f, indent=4)

print(f"Dictionary sorted and saved to {filename}")
print("Sorted dictionary:")
for key, value in sorted_dict.items():
    print(f"  {key}: {value}")