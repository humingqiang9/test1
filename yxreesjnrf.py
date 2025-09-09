import pymongo
import random
import string

def generate_random_string(length=8):
    """Generate a random string of fixed length."""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def insert_document():
    """Insert a sample document into MongoDB."""
    try:
        # Connect to MongoDB (assuming it's running locally on default port)
        client = pymongo.MongoClient("mongodb://localhost:27017/")
        
        # Access or create a database
        db = client["test_database"]
        
        # Access or create a collection
        collection = db["test_collection"]
        
        # Create a sample document
        document = {
            "name": "John Doe",
            "email": "john.doe@example.com",
            "age": 30,
            "random_id": generate_random_string()
        }
        
        # Insert the document
        result = collection.insert_one(document)
        
        print(f"Document inserted with ID: {result.inserted_id}")
        print(f"Document content: {document}")
        
        # Close the connection
        client.close()
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    insert_document()