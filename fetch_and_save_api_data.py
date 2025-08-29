#!/usr/bin/env python3
"""
Script to fetch data from a public API and save it to a randomly named file.
"""

import requests
import json
import random
import string
import os

def generate_random_filename(extension=".json"):
    """Generate a random filename with the specified extension."""
    random_chars = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"data_{random_chars}{extension}"

def fetch_data_from_api(url):
    """Fetch data from the specified API URL."""
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from API: {e}")
        return None
    except json.JSONDecodeError as e:
        print(f"Error decoding JSON response: {e}")
        return None

def save_data_to_file(data, filename):
    """Save data to a file."""
    try:
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        print(f"Data successfully saved to {filename}")
        return True
    except Exception as e:
        print(f"Error saving data to file: {e}")
        return False

def main():
    # Using JSONPlaceholder as an example public API
    api_url = "https://jsonplaceholder.typicode.com/posts"
    
    print(f"Fetching data from {api_url}...")
    data = fetch_data_from_api(api_url)
    
    if data:
        filename = generate_random_filename()
        print(f"Saving data to {filename}...")
        save_data_to_file(data, filename)
    else:
        print("Failed to fetch data. Exiting.")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())