from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api/data', methods=['GET'])
def get_data():
    # Sample JSON data
    data = {
        'message': 'Hello, World!',
        'status': 'success',
        'data': {
            'id': 123,
            'name': 'Sample Data',
            'values': [1, 2, 3, 4, 5]
        }
    }
    return jsonify(data)

@app.route('/', methods=['GET'])
def home():
    return "Welcome to the Flask JSON API! Visit /api/data to see JSON response."

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)