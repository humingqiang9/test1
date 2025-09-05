import pandas as pd
import random
import string

# Create a sample DataFrame
data = {
    'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank', 'Grace', 'Henry'],
    'age': [25, 32, 18, 47, 22, 35, 29, 41],
    'city': ['New York', 'London', 'Paris', 'Tokyo', 'Berlin', 'Sydney', 'Toronto', 'Rio'],
    'salary': [50000, 75000, 30000, 90000, 40000, 80000, 60000, 70000]
}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

# Filter the DataFrame (e.g., people older than 30 with salary greater than 50000)
filtered_df = df[(df['age'] > 30) & (df['salary'] > 50000)]

print("\nFiltered DataFrame (age > 30 and salary > 50000):")
print(filtered_df)

# Save filtered data to a CSV file
filtered_df.to_csv('filtered_data.csv', index=False)
print("\nFiltered data saved to 'filtered_data.csv'")