import requests
import json
import os
import time

# Test data
test_data = {
    "name": "Test Item",
    "value": 42,
    "description": "This is a test item"
}

# Send POST request to our FastAPI endpoint
try:
    response = requests.post("http://localhost:8000/data/", json=test_data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    
    # Check if file was created
    response_data = response.json()
    if "filename" in response_data:
        filename = response_data["filename"]
        if os.path.exists(filename):
            print(f"File {filename} was created successfully")
            with open(filename, "r") as f:
                saved_data = json.load(f)
                print(f"Saved data: {saved_data}")
        else:
            print(f"File {filename} was not found")
except Exception as e:
    print(f"Error during test: {e}")