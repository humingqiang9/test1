# Python script to generate a scatter plot with random data and save it with a random filename
import matplotlib.pyplot as plt
import numpy as np
import random
import string
import os

# Generate random data
np.random.seed(int.from_bytes(os.urandom(4), byteorder='little'))  # Set seed based on random bytes
n = 100
x = np.random.normal(50, 10, n)
y = 2 * x + np.random.normal(0, 5, n)  # Linear relationship with some noise

# Generate a random filename
random_string = ''.join(random.choices(string.ascii_lowercase, k=10))
filename = f"scatter_plot_{random_string}.png"

# Create the scatter plot and save to file
plt.figure(figsize=(10, 6))
plt.scatter(x, y, color='blue', alpha=0.7)
plt.title("Scatter Plot of Random Data")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.grid(True, alpha=0.3)
plt.savefig(filename, dpi=300, bbox_inches='tight')
plt.close()

print(f"Scatter plot saved as: {filename}")