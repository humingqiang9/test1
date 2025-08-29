
def calculate_average(numbers):
    """Calcula a média de uma lista de números."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)
