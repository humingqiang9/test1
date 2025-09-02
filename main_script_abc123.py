import time
import sys
import os

# Add the directory containing timing_utils.py to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'python_scripts'))

# Now we can import the decorator
from timing_utils import timing_decorator

@timing_decorator
def example_function(n):
    """An example function that sleeps for a short time."""
    time.sleep(n)
    return f"Slept for {n} seconds"

if __name__ == "__main__":
    result = example_function(0.5)
    print(result)