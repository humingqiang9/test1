# Load necessary library
library(readr)

# Load the CSV file
data <- read_csv("data.csv")

# Print summary statistics
print("Summary Statistics:")
print(summary(data))

# Print structure of the data
print("Data Structure:")
print(str(data))