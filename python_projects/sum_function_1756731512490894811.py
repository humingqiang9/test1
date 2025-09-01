def sum_numbers_in_list(numbers):
    """
    Calculate the sum of all numbers in a list.

    Args:
        numbers (list): A list of numbers.

    Returns:
        int or float: The sum of the numbers in the list.
    """
    total = 0
    for num in numbers:
        total += num
    return total


# Example usage
if __name__ == "__main__":
    example_list = [1, 2, 3, 4, 5]
    result = sum_numbers_in_list(example_list)
    print(f"The sum of {example_list} is {result}")
