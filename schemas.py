from pydantic import BaseModel
from typing import Optional

# Shared properties
class GroceryBase(BaseModel):
    name: str
    price: int
    quantity: int
    category: Optional[str] = None

# Properties for creation
class GroceryCreate(GroceryBase):
    pass

# Properties for update (all optional)
class GroceryUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[int] = None
    quantity: Optional[int] = None
    category: Optional[str] = None

# Properties for response
class Grocery(GroceryBase):
    id: int

    class Config:
        orm_mode = True  # Important for SQLAlchemy models to Pydantic
