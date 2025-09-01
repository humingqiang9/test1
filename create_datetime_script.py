#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import datetime
import random
import string
import os

def get_random_filename():
    """Generate a random filename with .py extension"""
    chars = string.ascii_lowercase + string.digits
    filename = ''.join(random.choice(chars) for _ in range(10))
    return filename + '.py'

def main():
    # Create the datetime script content
    script_content = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import datetime

# Get current date and time
current_datetime = datetime.datetime.now()

# Format the date and time
formatted_datetime = current_datetime.strftime("%Y-%m-%d %H:%M:%S")

# Print the current date and time
print(f"Current date and time: {formatted_datetime}")
'''

    # Generate a random filename
    random_filename = get_random_filename()
    
    # Write the script to a file with the random name
    with open(random_filename, 'w') as f:
        f.write(script_content)
    
    print(f"Script saved as: {random_filename}")
    
    # Execute the script to demonstrate it works
    os.system(f"python3 {random_filename}")

if __name__ == "__main__":
    main()
