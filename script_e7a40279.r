# R Script to Load CSV and Print Summary Statistics
# Generate a sample CSV data for demonstration
write.csv(mtcars, "sample_data.csv", row.names = FALSE)

# Load the CSV file
data <- read.csv("sample_data.csv")

# Print summary statistics
print("Summary Statistics:")
print(summary(data))

# Print structure of the data
print("Data Structure:")
print(str(data))

# Print first few rows
print("First 6 rows:")
print(head(data))