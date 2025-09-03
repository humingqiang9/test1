def sort_dict_by_values_desc(input_dict):
    """Sorts a dictionary by its values in descending order."""
    return dict(sorted(input_dict.items(), key=lambda item: item[1], reverse=True))

def main():
    example_dict = {
        'apple': 5,
        'banana': 2,
        'cherry': 8,
        'date': 1,
        'elderberry': 9,
        'fig': 3,
        'grape': 7,
    }

    print('Original dictionary:')
    print(example_dict)

    sorted_dict = sort_dict_by_values_desc(example_dict)

    print('Sorted dictionary (by values, descending):')
    print(sorted_dict)

if __name__ == '__main__':
    main()
