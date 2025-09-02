import requests
import json
import uuid
import os

def fetch_and_save_api_data():
    """
    Fetches data from a public API and saves it to a randomly named file.
    """
    # Using a public API that returns JSON data
    api_url = "https://jsonplaceholder.typicode.com/posts/1"
    
    try:
        # Fetch data from the API
        response = requests.get(api_url)
        response.raise_for_status()  # Raise an exception for bad status codes
        
        # Generate a random filename using UUID
        random_filename = f"api_data_{uuid.uuid4().hex}.json"
        
        # Save the data to the file
        with open(random_filename, 'w') as file:
            json.dump(response.json(), file, indent=4)
        
        print(f"Data successfully fetched and saved to {random_filename}")
        print(f"File size: {os.path.getsize(random_filename)} bytes")
        
        # Show a preview of the saved data
        print("\nPreview of saved data:")
        print("-" * 30)
        with open(random_filename, 'r') as file:
            data = json.load(file)
            print(json.dumps(data, indent=2))
            
        return random_filename
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from API: {e}")
        return None
    except Exception as e:
        print(f"Error saving data to file: {e}")
        return None

if __name__ == "__main__":
    print("Fetching data from public API...")
    filename = fetch_and_save_api_data()
    if filename:
        print(f"\nProcess completed. Check the file: {filename}")
    else:
        print("\nProcess failed.")