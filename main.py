from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

# Initialize FastAPI app
app = FastAPI(
    title="Grocery Store API",
    description="A simple CRUD API for managing grocery items",
    version="1.0.0"
)

# Pydantic model (schema)
class GroceryItem(BaseModel):
    id: int
    name: str
    quantity: int
    price: float
    category: Optional[str] = None

# Fake in-memory "database"
grocery_db: List[GroceryItem] = []

# -------------------
# CREATE
# -------------------
@app.post("/groceries/", response_model=GroceryItem)
def create_item(item: GroceryItem):
    # check if item with same id exists
    for db_item in grocery_db:
        if db_item.id == item.id:
            raise HTTPException(status_code=400, detail="Item with this ID already exists")
    grocery_db.append(item)
    return item

# -------------------
# READ (Get all items)
# -------------------
@app.get("/groceries/", response_model=List[GroceryItem])
def get_all_items():
    return grocery_db

# -------------------
# READ (Get single item by ID)
# -------------------
@app.get("/groceries/{item_id}", response_model=GroceryItem)
def get_item(item_id: int):
    for item in grocery_db:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")

# -------------------
# UPDATE (by ID)
# -------------------
@app.put("/groceries/{item_id}", response_model=GroceryItem)
def update_item(item_id: int, updated_item: GroceryItem):
    for index, db_item in enumerate(grocery_db):
        if db_item.id == item_id:
            grocery_db[index] = updated_item
            return updated_item
    raise HTTPException(status_code=404, detail="Item not found")

# -------------------
# DELETE (by ID)
# -------------------
@app.delete("/groceries/{item_id}")
def delete_item(item_id: int):
    for index, db_item in enumerate(grocery_db):
        if db_item.id == item_id:
            del grocery_db[index]
            return {"message": f"Item {item_id} deleted successfully"}
    raise HTTPException(status_code=404, detail="Item not found")

