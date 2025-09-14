import requests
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
