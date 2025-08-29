import random
import string

def merge_and_deduplicate_lists(list1, list2):
    """
    Merges two lists and removes duplicates while preserving order.
    
    Args:
        list1 (list): First list to merge
        list2 (list): Second list to merge
    
    Returns:
        list: A new list containing unique elements from both input lists
    """
    # Combine both lists
    merged_list = list1 + list2
    
    # Remove duplicates while preserving order
    unique_list = []
    seen = set()
    
    for item in merged_list:
        if item not in seen:
            unique_list.append(item)
            seen.add(item)
    
    return unique_list

def generate_random_filename():
    """Generates a random filename with .py extension"""
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_name}.py"

# Example usage
if __name__ == "__main__":
    # Example lists
    fruits = ['apple', 'banana', 'orange', 'apple']
    colors = ['red', 'blue', 'orange', 'green']
    
    # Merge and remove duplicates
    result = merge_and_deduplicate_lists(fruits, colors)
    print("Merged list without duplicates:", result)
    
    # Generate random filename
    filename = generate_random_filename()
    print("Random filename:", filename)