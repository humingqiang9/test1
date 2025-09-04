#!/usr/bin/env python3
"""
Matrix Multiplication with NumPy
This script demonstrates different ways to perform matrix multiplication using NumPy.
"""

import numpy as np

def main():
    # Create two sample matrices
    matrix_a = np.array([[1, 2, 3],
                         [4, 5, 6]])
    
    matrix_b = np.array([[7, 8],
                         [9, 10],
                         [11, 12]])
    
    print("Matrix A:")
    print(matrix_a)
    print("\nMatrix B:")
    print(matrix_b)
    
    # Method 1: Using np.dot()
    result1 = np.dot(matrix_a, matrix_b)
    print("\nResult using np.dot():")
    print(result1)
    
    # Method 2: Using @ operator (Python 3.5+)
    result2 = matrix_a @ matrix_b
    print("\nResult using @ operator:")
    print(result2)
    
    # Method 3: Using np.matmul()
    result3 = np.matmul(matrix_a, matrix_b)
    print("\nResult using np.matmul():")
    print(result3)
    
    # Verify that all methods produce the same result
    print("\nAll methods produce the same result:", 
          np.array_equal(result1, result2) and np.array_equal(result2, result3))

if __name__ == "__main__":
    main()