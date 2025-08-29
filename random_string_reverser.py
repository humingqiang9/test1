def reverse_string(s):
    """
    Reverses the given string.
    
    Args:
        s (str): The string to be reversed.
        
    Returns:
        str: The reversed string.
    """
    return s[::-1]

# Example usage
if __name__ == "__main__":
    example = "Hello, World!"
    reversed_example = reverse_string(example)
    print(f"Original: {example}")
    print(f"Reversed: {reversed_example}")