import random

# Generate a random number between 1 and 100
random_number = random.randint(1, 100)

# Print the random number
print(f"The generated random number is: {random_number}")

# Save the random number to a file
with open("random_number.txt", "w") as file:
    file.write(str(random_number))

print("The random number has been saved to 'random_number.txt'")