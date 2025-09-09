import random
import string
import os

# Read the template file
with open('/workspace/api_caller_template.py', 'r') as f:
    content = f.read()

# Generate a random filename
random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
file_name = f"{random_name}.py"

# Save to the randomly named file
with open(f'/workspace/{file_name}', 'w') as f:
    f.write(content)

print(f"Python script saved to: /workspace/{file_name}")