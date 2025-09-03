import random
import string

def sort_dict_by_values_desc(input_dict):
    """
    Sorts a dictionary by its values in descending order.
    
    Args:
        input_dict (dict): The dictionary to sort.
        
    Returns:
        dict: A new dictionary sorted by values in descending order.
    """
    # Sort the dictionary by values in descending order
    sorted_dict = dict(sorted(input_dict.items(), key=lambda item: item[1], reverse=True))
    return sorted_dict

def generate_random_filename(extension=".py"):
    """
    Generates a random filename with the given extension.
    
    Args:
        extension (str): The file extension to use.
        
    Returns:
        str: A random filename.
    """
    # Generate a random string of 10 characters
    random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
    return f"{random_string}{extension}"

def main():
    # Example dictionary
    example_dict = {
        'apple': 5,
        'banana': 2,
        'cherry': 8,
        'date': 1,
        'elderberry': 9,
        'fig': 3,
        'grape': 7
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
        f.write("def sort_dict_by_values_desc(input_dict):\n")
        f.write("    \"\"\"Sorts a dictionary by its values in descending order.\"\"\"\n")
        f.write("    return dict(sorted(input_dict.items(), key=lambda item: item[1], reverse=True))\n\n")
        
        f.write("def main():\n")
        f.write("    example_dict = {\n")
        for key, value in example_dict.items():
            f.write(f"        '{key}': {value},\n")
        f.write("    }\n\n")
        
        f.write("    print('Original dictionary:')\n")
        f.write("    print(example_dict)\n\n")
        
        f.write("    sorted_dict = sort_dict_by_values_desc(example_dict)\n\n")
        
        f.write("    print('Sorted dictionary (by values, descending):')\n")
        f.write("    print(sorted_dict)\n\n")
        
        f.write("if __name__ == '__main__':\n")
        f.write("    main()\n")
    
    print(f"\nScript saved to: {filename}")

if __name__ == "__main__":
    main()