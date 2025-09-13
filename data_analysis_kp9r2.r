# R Script to Load CSV and Print Summary Statistics
# Generate random data if file doesn't exist, then load and analyze

# Generate a sample CSV file for demonstration
set.seed(123)  # For reproducibility
sample_data <- data.frame(
  ID = 1:100,
  Age = sample(18:80, 100, replace = TRUE),
  Income = round(rnorm(100, mean = 50000, sd = 15000)),
  Score = runif(100, min = 0, max = 100)
)

# Write to CSV file
write.csv(sample_data, "sample_data.csv", row.names = FALSE)

# Load the CSV file
data <- read.csv("sample_data.csv")

# Print summary statistics
print("Summary Statistics:")
print(summary(data))

# Print structure of the data
print("Data Structure:")
print(str(data))

# Additional statistics
print("Standard Deviations:")
print(apply(data[, sapply(data, is.numeric)], 2, sd))