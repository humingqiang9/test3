import requests
import json
import random
import string

def generate_random_filename():
    """Generate a random filename with .py extension"""
    letters = string.ascii_lowercase
    random_name = ''.join(random.choice(letters) for i in range(10))
    return f"{random_name}.py"

def call_rest_api(url):
    """Call a REST API and return the response"""
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raises an HTTPError for bad responses
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error calling API: {e}")
        return None

def save_script_to_file():
    """Save this script to a randomly named .py file"""
    # Generate random filename
    filename = generate_random_filename()
    
    # Current script content (this will be the content we save)
    script_content = '''
import requests
import json

def call_rest_api(url):
    """Call a REST API and return the response"""
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error calling API: {e}")
        return None

def main():
    # Example API call to a public API
    api_url = "https://jsonplaceholder.typicode.com/posts/1"
    result = call_rest_api(api_url)
    
    if result:
        print("API Response:")
        print(json.dumps(result, indent=2))
    else:
        print("Failed to get API response")

if __name__ == "__main__":
    main()
'''
    
    # Save to file
    with open(filename, 'w') as f:
        f.write(script_content)
    
    print(f"Script saved to {filename}")
    return filename

def main():
    # Example API call to a public API
    api_url = "https://jsonplaceholder.typicode.com/posts/1"
    result = call_rest_api(api_url)
    
    if result:
        print("API Response:")
        print(json.dumps(result, indent=2))
    else:
        print("Failed to get API response")
        
    # Save this script to a random file
    saved_filename = save_script_to_file()
    print(f"Script was saved as: {saved_filename}")

if __name__ == "__main__":
    main()