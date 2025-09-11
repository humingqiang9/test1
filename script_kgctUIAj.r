# R Script to Load CSV and Print Summary Statistics
# Generate random data for demonstration
set.seed(123)  # For reproducibility
data <- data.frame(
  ID = 1:100,
  Age = sample(18:80, 100, replace = TRUE),
  Income = round(rnorm(100, mean = 50000, sd = 15000)),
  Score = runif(100, min = 0, max = 100)
)

# Write the data to a CSV file
write.csv(data, "sample_data.csv", row.names = FALSE)

# Load the CSV file
loaded_data <- read.csv("sample_data.csv")

# Print summary statistics
print("Summary Statistics:")
print(summary(loaded_data))

# Print structure of the data
print("Data Structure:")
str(loaded_data)

# Additional statistics
print("Standard Deviations:")
print(sapply(loaded_data[, sapply(loaded_data, is.numeric)], sd))

print("Correlation Matrix:")
print(cor(loaded_data[, sapply(loaded_data, is.numeric)]))