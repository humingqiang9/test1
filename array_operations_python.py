# Basic Array Operations in Python

# Import necessary library
import numpy as np

# Create an example array
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

# Calculate sum of array elements
arr_sum = np.sum(arr)

# Calculate mean of array elements
arr_mean = np.mean(arr)

# Display results
print("Array: ", arr)
print("Sum: ", arr_sum)
print("Mean: ", arr_mean)

# Let's also try with a random array
random_arr = np.random.randint(1, 101, 5)
print("\nRandom Array: ", random_arr)
print("Sum: ", np.sum(random_arr))
print("Mean: ", np.mean(random_arr))