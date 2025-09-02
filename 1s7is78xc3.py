def sort_dict_by_values(input_dict, reverse=True):
    """Sort a dictionary by its values."""
    return dict(sorted(input_dict.items(), key=lambda item: item[1], reverse=reverse))

# Example usage
example_dict = {
    'apple': 5,
    'banana': 2,
    'cherry': 8,
    'date': 1,
    'elderberry': 9,
    'fig': 3
}

sorted_dict = sort_dict_by_values(example_dict)
print('Sorted dictionary:', sorted_dict)
