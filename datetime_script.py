#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import datetime
import random
import string

def get_random_filename():
    """Generate a random filename with .py extension"""
    chars = string.ascii_lowercase + string.digits
    filename = ''.join(random.choice(chars) for _ in range(10))
    return filename + '.py'

def main():
    # Get current date and time
    current_datetime = datetime.datetime.now()
    
    # Format the date and time
    formatted_datetime = current_datetime.strftime("%Y-%m-%d %H:%M:%S")
    
    # Print the current date and time
    print(f"Current date and time: {formatted_datetime}")

if __name__ == "__main__":
    # Generate and print a random filename
    random_filename = get_random_filename()
    print(f"Random filename: {random_filename}")
    
    # Execute main function
    main()