import random
import string
import pymongo
from pymongo import MongoClient

def generate_random_string(length=10):
    """Generate a random string of fixed length"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def insert_document():
    # Connect to MongoDB (assuming it's running locally on default port)
    try:
        client = MongoClient('mongodb://localhost:27017/')
        
        # Access database and collection (they will be created if they don't exist)
        db = client['test_database']
        collection = db['test_collection']
        
        # Create a sample document
        document = {
            "_id": generate_random_string(8),
            "name": "Sample Document",
            "value": random.randint(1, 100),
            "tags": ["sample", "document", "pymongo"]
        }
        
        # Insert the document
        result = collection.insert_one(document)
        print(f"Document inserted with ID: {result.inserted_id}")
        
        # Verify the document was inserted
        retrieved_doc = collection.find_one({"_id": document["_id"]})
        print(f"Retrieved document: {retrieved_doc}")
        
        # Close the connection
        client.close()
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    insert_document()