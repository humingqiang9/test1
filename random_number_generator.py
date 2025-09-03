import random
import string

# Generate a random number between 1 and 100
random_number = random.randint(1, 100)

# Generate a random filename (8 characters long)
random_filename = ''.join(random.choices(string.ascii_letters + string.digits, k=8)) + '.txt'

# Write the random number to the file
with open(random_filename, 'w') as f:
    f.write(f"Random number: {random_number}\n")

print(f"Random number {random_number} has been saved to {random_filename}")