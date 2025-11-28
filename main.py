from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Animal
from schemas import AnimalResponse

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/animals/{animal_id}", response_model=AnimalResponse)
def get_animal(animal_id: int, db: Session = Depends(get_db)):
    animal = db.query(Animal).filter(Animal.id == animal_id).first()

    if not animal:
        raise HTTPException(
            status_code=404,
            detail=f"Animal with id {animal_id} not found"
        )

    if animal.age < 0:
        raise HTTPException(
            status_code=400,
            detail="Age cannot be negative"
        )

    return animal
