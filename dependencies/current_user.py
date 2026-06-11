from fastapi import Depends,HTTPException
from sqlalchemy.orm import Session
from dependencies.database import get_db
from dependencies.auth_dependency import Oauth2_schema
from auth.jwt_handler import verify_token
from models.user_model import User


def get_current_user(
        token:str=Depends(Oauth2_schema),
        db:Session=Depends(get_db)
):
    payload=verify_token(token)
    user_id=payload.get("user_id")
    if user_id is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )
    user=db.query(User).filter(
        User.id==user_id
    ).first()
    if not user:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )
    return user