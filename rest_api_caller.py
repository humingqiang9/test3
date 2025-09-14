import requests
import json
import random
import string
import os

def generate_random_filename():
    """Generate a random filename with .py extension"""
    random_name = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
    return f"{random_name}.py"

def call_rest_api(url):
    """Call a REST API and return the response"""
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error calling API: {e}")
        return None

def create_simplified_copy():
    """Create a simplified copy of this script with a random name"""
    filename = generate_random_filename()
    
    # Simple script content that demonstrates API calling
    simplified_content = '''import requests
import json

def call_rest_api(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None

# Example usage
api_url = "https://jsonplaceholder.typicode.com/posts/1"
data = call_rest_api(api_url)
if data:
    print(json.dumps(data, indent=2))
'''
    
    with open(filename, 'w') as f:
        f.write(simplified_content)
    
    return filename

def main():
    # Example API endpoint (JSONPlaceholder is a free testing API)
    api_url = "https://jsonplaceholder.typicode.com/posts/1"
    
    print("Calling REST API...")
    data = call_rest_api(api_url)
    
    if data:
        print("API Response:")
        print(json.dumps(data, indent=2))
        
        # Save a simplified version of the script to a randomly named file
        new_filename = create_simplified_copy()
        print(f"\\nSimplified script saved to: {new_filename}")
    else:
        print("Failed to retrieve data from API")

if __name__ == "__main__":
    main()