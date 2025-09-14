from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import uuid
import os

app = FastAPI()

class PostData(BaseModel):
    name: str
    email: str
    message: str

@app.post("/submit")
async def submit_data(data: PostData):
    # Generate a random filename
    filename = f"{uuid.uuid4().hex}.py"
    
    # Create the content for the file
    content = f"""# Generated from POST request
data = {{
    "name": "{data.name}",
    "email": "{data.email}",
    "message": "{data.message}",
    "filename": "{filename}"
}}
"""
    
    # Write to file
    try:
        with open(filename, "w") as file:
            file.write(content)
        return {"message": "Data saved successfully", "filename": filename}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)