#!/usr/bin/env python3

import os
import random
import string
import shutil

def generate_random_name(length=10):
    """Generate a random string of letters and digits"""
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

def main():
    # Original script name
    original_script = "/workspace/cleanup_old_files.sh"
    
    # Generate random name
    random_name = generate_random_name()
    new_script_name = f"/workspace/{random_name}_cleanup.sh"
    
    # Check if original script exists
    if not os.path.exists(original_script):
        print(f"Error: Original script {original_script} not found.")
        return 1
    
    # Copy the script with the new random name
    try:
        shutil.copy2(original_script, new_script_name)
        print(f"Script successfully saved as: {new_script_name}")
        
        # Make it executable
        os.chmod(new_script_name, 0o755)
        print(f"Made {new_script_name} executable.")
        
        return 0
    except Exception as e:
        print(f"Error copying script: {e}")
        return 1

if __name__ == "__main__":
    exit(main())