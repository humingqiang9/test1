#!/usr/bin/env python3
"""
Script to set a key-value pair in Redis
"""

import redis
import sys

def connect_to_redis():
    """Create a connection to Redis"""
    try:
        # Connect to Redis server on localhost, default port 6379
        r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
        # Test the connection
        r.ping()
        print("Connected to Redis successfully!")
        return r
    except redis.ConnectionError:
        print("Error: Unable to connect to Redis. Please ensure Redis server is running.")
        sys.exit(1)

def set_key_value(r, key, value):
    """Set a key-value pair in Redis"""
    try:
        r.set(key, value)
        print(f"Key '{key}' set with value '{value}'")
    except Exception as e:
        print(f"Error setting key-value: {e}")

def main():
    # Connect to Redis
    redis_client = connect_to_redis()
    
    # Set a sample key-value pair
    sample_key = "sample_key"
    sample_value = "sample_value"
    set_key_value(redis_client, sample_key, sample_value)
    
    # Verify it was set correctly
    retrieved_value = redis_client.get(sample_key)
    print(f"Retrieved value for '{sample_key}': {retrieved_value}")

if __name__ == "__main__":
    main()