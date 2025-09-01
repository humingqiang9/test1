import time
import functools

def timing_decorator(func):
    """
    A decorator that prints the execution time of a function.
    
    Args:
        func: The function to be decorated.
        
    Returns:
        The wrapped function.
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        execution_time = end_time - start_time
        print(f"Function '{func.__name__}' executed in {execution_time:.4f} seconds")
        return result
    return wrapper

# Example usage:
if __name__ == "__main__":
    @timing_decorator
    def example_function(n):
        """Example function that sleeps for n seconds."""
        time.sleep(n)
        return f"Slept for {n} seconds"
    
    # This will print the execution time of example_function
    result = example_function(2)
    print(result)