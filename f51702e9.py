from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import os

# Initialize FastAPI app
app = FastAPI()

# Define a data model for the POST request
class Item(BaseModel):
    name: str
    description: str
    price: float
    tax: float = None

# POST endpoint to receive data
@app.post("/items/")
async def create_item(item: Item):
    # Convert the item to a dictionary
    item_dict = item.dict()
    
    # Add a calculated field
    if item.tax:
        item_dict["total_price"] = item.price + item.tax
    else:
        item_dict["total_price"] = item.price
    
    # Save to a JSON file for persistence (in a real app, you'd use a database)
    filename = f"item_{item.name.lower().replace(' ', '_')}.json"
    with open(filename, "w") as f:
        json.dump(item_dict, f, indent=2)
    
    return {"message": "Item created successfully", "item": item_dict}

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "OK"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)