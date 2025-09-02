import requests
import json
import random
import string
import os

def generate_random_filename(extension=".json"):
    """Generate a random filename with the specified extension."""
    random_chars = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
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
            json.dump(data, f, indent=4)
        print(f"Data successfully saved to {filename}")
        return True
    except Exception as e:
        print(f"Error saving data to file: {e}")
        return False

def main():
    # Using JSONPlaceholder as a public API for demonstration
    # Let's try a different endpoint for variety
    api_url = "https://jsonplaceholder.typicode.com/users"
    
    print("Fetching data from API...")
    data = fetch_data_from_api(api_url)
    
    if data:
        filename = generate_random_filename()
        print(f"Saving data to {filename}...")
        save_data_to_file(data, filename)
    else:
        print("Failed to fetch data. Exiting.")

if __name__ == "__main__":
    main()