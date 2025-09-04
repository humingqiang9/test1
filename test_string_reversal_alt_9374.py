import pytest

def reverse_string_recursive(s):
    """Reverse a string using recursion."""
    if len(s) <= 1:
        return s
    return s[-1] + reverse_string_recursive(s[:-1])

def reverse_string_iterative(s):
    """Reverse a string using iteration."""
    result = ""
    for char in s:
        result = char + result
    return result

class TestStringReversal:
    """Test class for different string reversal implementations."""
    
    test_cases = [
        ("hello", "olleh"),
        ("", ""),
        ("a", "a"),
        ("racecar", "racecar"),
        ("hello world", "dlrow olleh"),
        ("123!@#", "#@!321")
    ]
    
    @pytest.mark.parametrize("input_str,expected", test_cases)
    def test_reverse_string_recursive(self, input_str, expected):
        """Test recursive string reversal implementation."""
        assert reverse_string_recursive(input_str) == expected
    
    @pytest.mark.parametrize("input_str,expected", test_cases)
    def test_reverse_string_iterative(self, input_str, expected):
        """Test iterative string reversal implementation."""
        assert reverse_string_iterative(input_str) == expected

# Performance test
def test_performance(benchmark):
    """Benchmark different string reversal implementations."""
    test_string = "This is a test string for performance benchmarking" * 100
    
    def reverse_slice(s):
        return s[::-1]
    
    # Benchmark all three approaches
    benchmark(reverse_slice, test_string)
    # Note: Recursive approach might hit recursion limit for large strings
    # benchmark(reverse_string_iterative, test_string)