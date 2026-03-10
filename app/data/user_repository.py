from sqlalchemy.orm import Session
from app.data.models import User

def create_user(db: Session, age: int, height_cm: float, diet_preference: str):
    new_user = User(
        age=age,
        height_cm=height_cm,
        diet_preference=diet_preference
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user
