from flask_app_7jk3m import app
import json

# Create a test client
with app.test_client() as client:
    # Test the home route
    response = client.get('/')
    print("Home route response:", response.data.decode())
    
    # Test the JSON route
    response = client.get('/api/data')
    print("JSON route response:", response.get_json())