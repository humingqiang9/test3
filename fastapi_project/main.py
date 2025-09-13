from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uuid
import json
import os

# Create FastAPI instance
app = FastAPI(title="Post Data API", description="API for handling POST requests")

# Define data model
class DataModel(BaseModel):
    name: str
    value: int
    description: str = None

# POST endpoint
@app.post("/data/", response_model=dict)
async def post_data(data: DataModel):
    """
    Accepts POST requests with data and saves it to a file with a random name.
    """
    # Generate random filename
    filename = f"data_{uuid.uuid4().hex}.json"
    
    # Convert data to dictionary
    data_dict = data.dict()
    
    # Save to file
    try:
        with open(filename, "w") as f:
            json.dump(data_dict, f, indent=2)
        return {"message": "Data saved successfully", "filename": filename}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error saving data: {str(e)}")

# Health check endpoint
@app.get("/health/")
def health_check():
    return {"status": "OK"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)