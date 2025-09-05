import pymongo
import random
import string

def generate_random_name(length=8):
    """Generate a random string for the database name"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

# MongoDB connection
client = pymongo.MongoClient("mongodb://localhost:27017/")

# Generate random database and collection names
db_name = generate_random_name()
collection_name = generate_random_name()

# Access database and collection
db = client[db_name]
collection = db[collection_name]

# Document to insert
document = {
    "name": "John Doe",
    "email": "john.doe@example.com",
    "age": 30,
    "city": "New York"
}

# Insert the document
result = collection.insert_one(document)

print(f"Connected to database: {db_name}")
print(f"Using collection: {collection_name}")
print(f"Inserted document with ID: {result.inserted_id}")

# Verify the insertion by finding the document
found_document = collection.find_one({"_id": result.inserted_id})
print(f"Retrieved document: {found_document}")

# Close the connection
client.close()