import numpy as np

# Create two random matrices
A = np.random.rand(3, 4)
B = np.random.rand(4, 3)

print("Matrix A:")
print(A)
print("\nMatrix B:")
print(B)

# Perform matrix multiplication
C = np.dot(A, B)

print("\nResult of A * B:")
print(C)

# Alternative way to perform matrix multiplication
D = A @ B

print("\nResult of A @ B (alternative syntax):")
print(D)

# Verify that both methods produce the same result
print("\nAre both methods equal?", np.allclose(C, D))