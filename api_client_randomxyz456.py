import requests
import json
import random
import string

def generate_random_string(length=8):
    """Generate a random string of specified length"""
    chars = string.ascii_lowercase + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def call_rest_api_get(url, params=None):
    """Call a REST API with GET method"""
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error calling API: {e}")
        return None

def call_rest_api_post(url, data=None):
    """Call a REST API with POST method"""
    try:
        headers = {'Content-Type': 'application/json'}
        response = requests.post(url, json=data, headers=headers, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error calling API: {e}")
        return None

def main():
    # Example GET request
    print("=== GET Request Example ===")
    get_url = "https://jsonplaceholder.typicode.com/posts"
    params = {'userId': 1}
    
    print(f"Calling REST API: {get_url} with params {params}")
    data = call_rest_api_get(get_url, params)
    
    if data and isinstance(data, list) and len(data) > 0:
        print(f"Retrieved {len(data)} posts. First post:")
        print(json.dumps(data[0], indent=2))
    else:
        print("Failed to retrieve data from API")
    
    print("\n=== POST Request Example ===")
    # Example POST request
    post_url = "https://jsonplaceholder.typicode.com/posts"
    post_data = {
        "title": "Python Requests Demo",
        "body": "This is a demo of using the Python requests library",
        "userId": 1
    }
    
    print(f"Posting to REST API: {post_url}")
    response = call_rest_api_post(post_url, post_data)
    
    if response:
        print("Post response:")
        print(json.dumps(response, indent=2))
    else:
        print("Failed to post data to API")

if __name__ == "__main__":
    # Generate a random filename for demonstration
    random_filename = f"api_demo_{generate_random_string()}.py"
    print(f"This script could be saved as: {random_filename}\n")
    
    main()