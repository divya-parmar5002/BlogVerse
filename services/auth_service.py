from sqlalchemy.orm import Session
from models.user_model import User
from schemas.user_schema import UserCreate
from auth.hashing import hash_password,verify_password
from fastapi import HTTPException
from auth.jwt_handler import create_access_token,create_refresh_token,verify_token,create_reset_token
from services.email_service import send_reset_email




def register_user(user:UserCreate,db:Session):
    existing_user=db.query(User).filter(User.email==user.email).first()
    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="EMail already registered"
        )
    hashed_pw=hash_password(user.password)    

    new_user=User(
    username=user.username,
    email=user.email,
    hashed_password=hashed_pw,
    role="user"
)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def login_user(form_data,db):
    user=db.query(User).filter(
        User.email == form_data.username).first()
    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )
    if not verify_password(
        form_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )
    access_token = create_access_token(
        {
            "user_id":user.id,
            "email":user.email,
            "role":user.role,
            "type":"access"
        }
    )
    refresh_token=create_refresh_token({
        "user_id":user.id
    })
    return {
        "access_token":access_token,
        "refresh_token":refresh_token,
        "token_type":"bearer"
    }



def refresh_access_token(refresh_token: str):
    
    payload = verify_token(refresh_token)

    if payload.get("type") != "refresh":
        raise HTTPException(
            status_code=401,
            detail="Invalid refresh token"
        )

    new_access_token = create_access_token(
        {
            "user_id": payload["user_id"],
            "type": "access"
        }
    )

    return {
        "access_token": new_access_token,
        "token_type": "bearer"
    }
    
def change_password_service(
        request,
        current_user,
        db
):
    if not verify_password(
        request.old_password,
        current_user.hashed_password
    ):
        raise HTTPException(
            status_code=400,
            detail="Old password is incorrect"
        )  
    current_user.hashed_password=hash_password(
          request.new_password
      )
    
    db.commit()
    db.refresh(current_user)
    return{
        "message": "password changed successfully"
    }

async def forgot_password_service(
        request,
        db
):
    user=db.query(User).filter(
        User.email==request.email
    ).first()
    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    reset_token = create_reset_token(
        {
            "user_id": user.id
        }
    )
    
    reset_link=(
        f"http://localhost/reset-password?"
        f"token={reset_token}"
    )
    await send_reset_email(
        user.email,
        reset_link
    )
    return {
        "message":"Password reset link sent successfully"
    }

def reset_password_service(
        request,
        db
):
    try:
        payload=verify_token(
            request.token
        )
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid or expired reset token"
        )    
    user_id=payload.get(
        "user_id"
    )
    if user_id is None:
        raise HTTPException(
            status_code=400,
            detail="Ivalid token"
        )
    user = db.query(User).filter(
        User.id==user_id
    ).first()
    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    user.hashed_password=hash_password(
        request.new_password
    )
    db.commit()
    db.refresh(user)
    return {
        "message":
        "Password reset successfully"
    }
