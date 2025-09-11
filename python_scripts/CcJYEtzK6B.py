#!/usr/bin/env python3
"""
PyMongo script to insert a document into a MongoDB collection
"""

import pymongo
from pymongo.errors import ServerSelectionTimeoutError
import random
import string


def generate_random_name(length=8):
    """Generate a random string for document name"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def insert_document():
    """Insert a sample document into MongoDB"""
    # Create a sample document
    document = {
        "name": generate_random_name(),
        "type": "sample",
        "value": random.randint(1, 100),
        "tags": ["mongodb", "pymongo", "tutorial"]
    }
    
    try:
        # Connect to MongoDB (assuming it's running locally on default port)
        client = pymongo.MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=2000)
        
        # Access database (creates it if it doesn't exist)
        db = client["test_database"]
        
        # Access collection (creates it if it doesn't exist)
        collection = db["sample_collection"]
        
        # Insert the document
        result = collection.insert_one(document)
        
        print(f"Successfully inserted document with ID: {result.inserted_id}")
        print(f"Document content: {document}")
        
        # Close the connection
        client.close()
        
        return result.inserted_id
        
    except ServerSelectionTimeoutError:
        print("Could not connect to MongoDB. Please ensure MongoDB is installed and running on localhost:27017")
        print("Document that would have been inserted:", document)
        return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None


if __name__ == "__main__":
    insert_document()