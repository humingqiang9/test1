import random
import string
import shutil

# Generate a random filename
letters = string.ascii_lowercase
random_name = ''.join(random.choice(letters) for i in range(10))
filename = random_name + ".py"

# Copy the template to the new file
shutil.copy('/workspace/mysql_query_template.py', f'/workspace/{filename}')

print(f"Python script with SELECT query saved to {filename}")