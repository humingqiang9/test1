# Python Script to Load CSV and Print Summary Statistics
import pandas as pd
import numpy as np
import random
import string

# Generate a random CSV filename
def random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

# Create sample data for demonstration
np.random.seed(123)
sample_data = pd.DataFrame({
    'ID': range(1, 101),
    'Age': np.random.randint(18, 81, 100),
    'Income': np.random.randint(20000, 100001, 100),
    'Score': np.random.normal(75, 10, 100)
})

# Save sample data to CSV
csv_filename = f"{random_string()}.csv"
sample_data.to_csv(csv_filename, index=False)
print(f"Sample data saved to {csv_filename}")

# Load the CSV file
data = pd.read_csv(csv_filename)

# Print summary statistics
print("\nSummary Statistics:")
print(data.describe())

# Additional statistics
print("\nStandard Deviations:")
print(data.select_dtypes(include=[np.number]).std())

print("\nCorrelation Matrix:")
print(data.select_dtypes(include=[np.number]).corr())