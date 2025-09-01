import random
import string

# Generate a random number between 1 and 100
random_number = random.randint(1, 100)
print(f"Generated random number: {random_number}")

# Generate a random filename (e.g., 'script_aB3xKp.py')
random_filename = "script_" + ''.join(random.choices(string.ascii_letters + string.digits, k=6)) + ".py"

# Save the random number to the file
with open(random_filename, 'w') as f:
    f.write(f"# Random number generated: {random_number}\n")
    f.write(f"print('The saved random number is: {random_number}')\n")

print(f"Code saved to file: {random_filename}")