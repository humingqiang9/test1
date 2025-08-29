#!/usr/bin/env python3
"""
Test script for Flask login application
"""
import requests
import time

# Base URL for our Flask app
BASE_URL = "http://localhost:5000"

def test_login():
    print("Testing Flask Login Application")
    print("=" * 35)
    
    # Test 1: Valid login
    print("\n1. Testing valid login credentials...")
    response = requests.post(
        f"{BASE_URL}/login",
        json={"username": "admin", "password": "password123"}
    )
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    
    # Store session cookie for later use
    session_cookie = response.cookies
    
    # Test 2: Invalid login
    print("\n2. Testing invalid login credentials...")
    response = requests.post(
        f"{BASE_URL}/login",
        json={"username": "admin", "password": "wrongpassword"}
    )
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    
    # Test 3: Profile access with valid session
    print("\n3. Testing profile access with valid session...")
    response = requests.get(
        f"{BASE_URL}/profile",
        cookies=session_cookie
    )
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    
    # Test 4: Logout
    print("\n4. Testing logout...")
    response = requests.post(
        f"{BASE_URL}/logout",
        cookies=session_cookie
    )
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    
    # Test 5: Profile access after logout
    print("\n5. Testing profile access after logout...")
    response = requests.get(
        f"{BASE_URL}/profile",
        cookies=session_cookie
    )
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")

if __name__ == "__main__":
    # Wait a moment for the server to start
    time.sleep(2)
    
    try:
        test_login()
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to Flask server. Make sure it's running on port 5000.")