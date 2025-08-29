import requests
import json
import random
import string
import os

def generate_random_filename(length=10, extension='.json'):
    """Generate a random filename with specified length and extension."""
    chars = string.ascii_lowercase + string.digits
    random_name = ''.join(random.choice(chars) for _ in range(length))
    return random_name + extension

def fetch_and_save_api_data():
    """Fetch data from a public API and save it to a randomly named file."""
    # Using jsonplaceholder.typicode.com as an alternative public API
    api_url = "https://jsonplaceholder.typicode.com/posts/1"
    
    try:
        # Fetch data from the API with a timeout
        response = requests.get(api_url, timeout=10)
        response.raise_for_status()  # Raise an exception for bad status codes
        
        # Generate a random filename
        filename = generate_random_filename()
        
        # Save the data to the file
        with open(filename, 'w') as file:
            json.dump(response.json(), file, indent=2)
        
        print(f"Data successfully fetched and saved to {filename}")
        print(f"File size: {os.path.getsize(filename)} bytes")
        return filename
        
    except requests.exceptions.Timeout:
        print("Error: Request timed out. Please check your network connection.")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from API: {e}")
        return None
    except Exception as e:
        print(f"Error saving data to file: {e}")
        return None

if __name__ == "__main__":
    print("Fetching data from public API...")
    saved_file = fetch_and_save_api_data()
    if saved_file:
        print("Operation completed successfully!")
    else:
        print("Operation failed.")