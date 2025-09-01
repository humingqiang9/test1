import random
import string

def generate_random_filename(extension='.py'):
    """Generates a random filename with the given extension."""
    letters_and_digits = string.ascii_letters + string.digits
    random_string = ''.join(random.choice(letters_and_digits) for _ in range(10))
    return random_string + extension

# Example usage of the timer decorator
from timer_decorator import timer

@timer
def example_function(n):
    """An example function that sleeps for 'n' seconds."""
    time.sleep(n)
    return n * 2

if __name__ == "__main__":
    import time
    filename = generate_random_filename()
    print(f"Generated filename: {filename}")
    result = example_function(2)
    print(f"Result: {result}")
