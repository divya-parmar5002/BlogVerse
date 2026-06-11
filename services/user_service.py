from sqlalchemy.orm import Session
from models.user_model import User
from fastapi import HTTPException


def get_all_user_service(db: Session):
    return db.query(User).all()
def get_user_by_id_service(user_id: int, db: Session):
    
    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user
def delete_user_service(user_id: int, db: Session):
    
    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    db.delete(user)
    db.commit()

    return {"message": "User deleted successfully"}
