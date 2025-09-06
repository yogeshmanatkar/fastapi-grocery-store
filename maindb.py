from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
import models, schemas

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Grocery Store API with PostgreSQL")

# Dependency for DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/groceries/", response_model=schemas.Grocery)
def create_item(item: schemas.GroceryCreate, db: Session = Depends(get_db)):
    db_item = models.GroceryItem(**item.model_dump())  # replaced dict() with model_dump()
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


@app.get("/groceries/", response_model=list[schemas.Grocery])
def get_all_items(db: Session = Depends(get_db)):
    return db.query(models.GroceryItem).all()


@app.get("/groceries/{item_id}", response_model=schemas.Grocery)
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.GroceryItem).filter(models.GroceryItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@app.put("/groceries/{item_id}", response_model=schemas.Grocery)
def update_item(item_id: int, updated: schemas.GroceryUpdate, db: Session = Depends(get_db)):
    item = db.query(models.GroceryItem).filter(models.GroceryItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    for key, value in updated.model_dump().items():  # replaced dict() with model_dump()
        setattr(item, key, value)

    db.commit()
    db.refresh(item)
    return item


@app.delete("/groceries/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.GroceryItem).filter(models.GroceryItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    db.delete(item)
    db.commit()
    return {"message": f"Item {item_id} deleted successfully"}
