#!/usr/bin/env python3
"""
Python Script to Load CSV and Print Summary Statistics
Generates random data if file doesn't exist, then loads and analyzes it
"""

import pandas as pd
import numpy as np
import random

# Generate a sample CSV file for demonstration
np.random.seed(123)  # For reproducibility
sample_data = pd.DataFrame({
    'ID': range(1, 101),
    'Age': [random.randint(18, 80) for _ in range(100)],
    'Income': np.round(np.random.normal(50000, 15000, 100)).astype(int),
    'Score': np.random.uniform(0, 100, 100)
})

# Write to CSV file
sample_data.to_csv('sample_data.csv', index=False)
print("Created sample_data.csv with random data")

# Load the CSV file
data = pd.read_csv('sample_data.csv')

# Print summary statistics
print("\n=== Summary Statistics ===")
print(data.describe())

# Print data structure info
print("\n=== Data Structure ===")
print(data.info())

# Additional statistics
print("\n=== Standard Deviations ===")
print(data.select_dtypes(include=[np.number]).std())