from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from schemas.user_schema import UserCreate,RefreshTokenRequest ,ChangePasswordRequest,UserLogin,ForgetPasswordRequest,ResetPasswordRequest
from dependencies.database import get_db
from services.auth_service import register_user,login_user,refresh_access_token,change_password_service,forgot_password_service,reset_password_service
from dependencies.current_user import get_current_user
from fastapi.security import OAuth2PasswordRequestForm
from auth.jwt_handler import verify_token


router_registered=APIRouter()

@router_registered.post("/register")
def register(user:UserCreate,db:Session=Depends(get_db)):
    created_user=register_user(user,db)

    return{
        "message":"User registerd successfully",
        "user":
        {
            "id":created_user.id,
            "username":created_user.username,
            "email":created_user.email
        }
    }

@router_registered.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm =Depends(),
    db: Session = Depends(get_db)
):
    return login_user(form_data,db)

@router_registered.get("/me")
def get_me(
    current_user=Depends(get_current_user)

):
    return {
        "id":current_user.id,
        "username":current_user.username,
        "email":current_user.email

}

@router_registered.post("/verify-token")
def verify_my_token(token:str):
    return verify_token(token)

@router_registered.post("/refresh")
def refresh_token(
    request:RefreshTokenRequest
):
    return refresh_access_token(
        request.refresh_token
    )


@router_registered.post ("/change-password")
def change_password(
    request: ChangePasswordRequest,
    current_user=Depends(get_current_user),
    db: Session=Depends(get_db)
):
    return change_password_service(
        request,
        current_user,
        db
    )

@router_registered.post("/forgot-password")
async def forget_password(
    request:ForgetPasswordRequest,
    db: Session = Depends(get_db)
):
    return await forgot_password_service(
        request,
        db
    )

@router_registered.post("/reset-password")
def reset_password(
    request:ResetPasswordRequest,
    db: Session=Depends(get_db)
):
    return reset_password_service(
        request,
        db
    )