def sum_1_to_100():
    """
    Calculates the sum of integers from 1 to 100.
    
    Returns:
        int: The sum of numbers from 1 to 100.
    """
    return sum(range(1, 101))

# Example usage
if __name__ == "__main__":
    result = sum_1_to_100()
    print(f"The sum of numbers from 1 to 100 is: {result}")