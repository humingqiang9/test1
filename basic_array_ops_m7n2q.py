# Basic Array Operations in Pure Python

# Create an example array (list)
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Calculate sum of array elements
arr_sum = sum(arr)

# Calculate mean of array elements
arr_mean = sum(arr) / len(arr)

# Display results
print("Array: ", arr)
print("Sum: ", arr_sum)
print("Mean: ", arr_mean)

# Let's also try with a random array
import random
random_arr = [random.randint(1, 100) for _ in range(5)]
print("\nRandom Array: ", random_arr)
print("Sum: ", sum(random_arr))
print("Mean: ", sum(random_arr) / len(random_arr))