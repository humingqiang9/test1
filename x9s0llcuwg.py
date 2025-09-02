import random
import string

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

print('Original dictionary:')
print(example_dict)

# Sort the dictionary by values in descending order
sorted_dict = sort_dict_by_values_desc(example_dict)

print('Sorted dictionary (by values, descending):')
print(sorted_dict)
