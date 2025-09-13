from flask import Flask, jsonify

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
            "values": [1, 2, 3, 4, 5]
        }
    }
    return jsonify(data)

@app.route('/api/status', methods=['GET'])
def get_status():
    status_data = {
        "application": "Flask JSON API",
        "version": "1.0",
        "status": "running"
    }
    return jsonify(status_data)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)