import random
import string

def generate_random_filename(extension=".py"):
    """Generate a random filename with the given extension."""
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return random_name + extension

def sort_dict_by_values_desc(input_dict):
    """Sort a dictionary by its values in descending order."""
    return dict(sorted(input_dict.items(), key=lambda item: item[1], reverse=True))

def main():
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
    
    # Save to a file with random name
    filename = generate_random_filename()
    with open(filename, 'w') as f:
        f.write("# Dictionary sorted by values in descending order\n")
        f.write(f"sorted_data = {sorted_dict}\n")
    
    print(f"\nSorted dictionary saved to: {filename}")

if __name__ == "__main__":
    main()