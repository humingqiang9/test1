import uuid

def generate_random_filename(extension=".py"):
    """Generates a random filename with the given extension."""
    return f"{uuid.uuid4()}{extension}"

def read_and_print_file(filename):
    """Reads the content of a file and prints it."""
    try:
        with open(filename, 'r') as file:
            content = file.read()
            print(content)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")

# Example usage:
# Create a sample file to read
sample_filename = "sample.txt"
with open(sample_filename, 'w') as f:
    f.write("Hello, World!\nThis is a sample file.\n")

# Generate a random filename for our script
random_script_name = generate_random_filename()

# Print the random filename that would be used
print(f"Script would be saved as: {random_script_name}")

# Read and print the sample file
read_and_print_file(sample_filename)