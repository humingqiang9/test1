import secrets
import string
from typing import List, Tuple

def calculate_weighted_average(grades: List[float], weights: List[float]) -> float:
    """
    Calculate the weighted average of grades based on their corresponding weights.
    
    Args:
        grades: A list of grade values (float or int)
        weights: A list of weights corresponding to each grade (float or int)
        
    Returns:
        float: The weighted average of the grades
        
    Raises:
        ValueError: If the lengths of grades and weights lists don't match,
                    if lists are empty, or if total weight is zero
    """
    if len(grades) != len(weights):
        raise ValueError("The number of grades must match the number of weights")
    
    if len(grades) == 0:
        raise ValueError("Grade and weight lists cannot be empty")
    
    total_weighted_sum = sum(grade * weight for grade, weight in zip(grades, weights))
    total_weight = sum(weights)
    
    if total_weight == 0:
        raise ValueError("Total weight cannot be zero")
    
    return total_weighted_sum / total_weight

def generate_random_filename(length: int = 10) -> str:
    """
    Generate a random filename with specified length.
    
    Args:
        length: Length of the random part of the filename (default: 10)
        
    Returns:
        str: Random filename with .py extension
    """
    characters = string.ascii_letters + string.digits
    random_string = ''.join(secrets.choice(characters) for _ in range(length))
    return f"weighted_avg_{random_string}.py"

# Example usage
if __name__ == "__main__":
    # Example grades and weights
    example_grades = [85, 90, 78, 92]
    example_weights = [0.2, 0.3, 0.25, 0.25]
    
    try:
        result = calculate_weighted_average(example_grades, example_weights)
        print(f"Grades: {example_grades}")
        print(f"Weights: {example_weights}")
        print(f"Weighted Average: {result:.2f}")
        
        # Generate random filename
        filename = generate_random_filename()
        print(f"Random filename: {filename}")
    except ValueError as e:
        print(f"Error: {e}")