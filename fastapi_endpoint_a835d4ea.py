from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uuid

# Initialize FastAPI app
app = FastAPI(title="Sample API", description="A simple API with a POST endpoint")

# Pydantic model for our POST request
class Item(BaseModel):
    name: str
    description: str = None
    price: float
    tax: float = None

# POST endpoint
@app.post("/items/", status_code=201)
async def create_item(item: Item):
    """
    Create a new item.
    
    - **name**: The name of the item
    - **description**: Optional description
    - **price**: Price of the item
    - **tax**: Optional tax value
    """
    # In a real application, you would save this to a database
    # For this example, we'll just return the item with an ID
    item_dict = item.dict()
    item_dict["id"] = str(uuid.uuid4())
    
    if item.tax:
        item_dict["price_with_tax"] = item.price + item.tax
    else:
        item_dict["price_with_tax"] = item.price
    
    return item_dict

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "OK"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)