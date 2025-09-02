def calculate_average(numbers):
    """Calculates the average of a list of numbers."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

# Example usage
if __name__ == "__main__":
    data = [1, 2, 3, 4, 5]
    avg = calculate_average(data)
    print(f"The average is: {avg}")