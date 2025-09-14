import requests
import time
import subprocess
import sys

def test_flask_app():
    # Start the Flask app in the background
    process = subprocess.Popen([sys.executable, 'flask_app_12345.py'], 
                              stdout=subprocess.PIPE, 
                              stderr=subprocess.PIPE)
    
    # Give it a moment to start
    time.sleep(3)
    
    try:
        # Test the home route
        response = requests.get('http://localhost:5000/')
        print(f"Home route status code: {response.status_code}")
        print(f"Home route content: {response.text}")
        
        # Test the JSON route
        response = requests.get('http://localhost:5000/api/data')
        print(f"\nAPI route status code: {response.status_code}")
        print(f"API route content: {response.json()}")
        
    except Exception as e:
        print(f"Error testing Flask app: {e}")
    finally:
        # Terminate the Flask app
        process.terminate()
        process.wait()

if __name__ == "__main__":
    test_flask_app()