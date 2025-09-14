from flask import Flask, jsonify

# Create the app exactly as in our file
app = Flask(__name__)

@app.route('/api/data', methods=['GET'])
def get_data():
    # Sample JSON data
    data = {
        "message": "Hello, World!",
        "status": "success",
        "data": {
            "id": 123,
            "name": "Sample Data",
            "items": ["item1", "item2", "item3"]
        }
    }
    return jsonify(data)

@app.route('/', methods=['GET'])
def home():
    return "Flask app with JSON endpoint is running!"

# Test the routes
with app.test_client() as client:
    # Test the home route
    response = client.get('/')
    print("Home route response:", response.data.decode())
    
    # Test the JSON route
    response = client.get('/api/data')
    print("JSON route response:", response.get_json())