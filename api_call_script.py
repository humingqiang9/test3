import requests
import json
import random
import string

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

def main():
    # Example API endpoint (JSONPlaceholder is a free testing API)
    api_url = "https://jsonplaceholder.typicode.com/posts/1"
    
    print("Calling REST API...")
    data = call_rest_api(api_url)
    
    if data:
        print("API Response:")
        print(json.dumps(data, indent=2))
        
        # Save the script itself to a randomly named file
        filename = generate_random_filename()
        with open(__file__, 'r') as source_file:
            content = source_file.read()
        
        with open(filename, 'w') as target_file:
            target_file.write(content)
        
        print(f"\\nScript saved to: {filename}")
    else:
        print("Failed to retrieve data from API")

if __name__ == "__main__":
    main()