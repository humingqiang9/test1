# Basic Array Operations in Julia

# Create an example array
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Calculate sum of array elements
arr_sum = sum(arr)

# Calculate mean of array elements
arr_mean = mean(arr)

# Display results
println("Array: ", arr)
println("Sum: ", arr_sum)
println("Mean: ", arr_mean)

# Let's also try with a random array
random_arr = rand(1:100, 5)
println("\nRandom Array: ", random_arr)
println("Sum: ", sum(random_arr))
println("Mean: ", mean(random_arr))