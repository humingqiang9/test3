# FastAPI POST Endpoint

This project demonstrates a FastAPI endpoint that accepts POST requests and saves the data to a randomly named JSON file.

## Features

- Accepts POST requests at `/data/` endpoint
- Validates incoming data using Pydantic models
- Generates a random filename for each saved data item
- Returns confirmation with the filename where data was saved
- Includes a health check endpoint at `/health/`

## Installation

1. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Start the server:
   ```
   python main.py
   ```

2. Send a POST request to `http://localhost:8000/data/` with JSON data:
   ```json
   {
     "name": "Example Name",
     "value": 123,
     "description": "Optional description"
   }
   ```

3. The server will respond with:
   ```json
   {
     "message": "Data saved successfully",
     "filename": "data_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx.json"
   }
   ```

## Endpoints

- `POST /data/` - Accepts data and saves to a file
- `GET /health/` - Health check endpoint

## Data Model

The endpoint expects data in the following format:
```json
{
  "name": "string",           // Required
  "value": "integer",         // Required
  "description": "string"     // Optional
}
</file_text>