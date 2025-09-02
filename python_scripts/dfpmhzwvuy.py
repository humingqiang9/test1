import random

def generate_random_number():
    """Generate and return a random number between 1 and 100"""
    return random.randint(1, 100)

# Generate and print the random number
random_number = generate_random_number()
print(f"The generated random number is: {random_number}")
