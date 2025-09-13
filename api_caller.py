import requests
import json
import random
import string

def generate_random_filename():
    """Generate a random filename with .py extension"""
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_name}.py"

def call_rest_api_and_save(url):
    """Call a REST API and save the response to a randomly named Python file"""
    try:
        # Make the API call
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes
        
        # Create the content for our Python file
        content = f'''# API Response Data
# URL: {url}
# Status Code: {response.status_code}
# Retrieved: {response.headers.get('date', 'N/A')}

import json

# Response data
data = {json.dumps(response.json(), indent=2)}

# Print the data
print(json.dumps(data, indent=2))
'''
        
        # Generate a random filename
        filename = generate_random_filename()
        
        # Write the content to the file
        with open(filename, 'w') as f:
            f.write(content)
        
        print(f"API response saved to {filename}")
        return filename
        
    except requests.exceptions.RequestException as e:
        print(f"Error calling API: {e}")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None

if __name__ == "__main__":
    # Example usage with a public API
    api_url = "https://jsonplaceholder.typicode.com/posts/1"
    call_rest_api_and_save(api_url)