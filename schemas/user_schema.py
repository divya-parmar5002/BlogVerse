from pydantic import BaseModel,EmailStr

class UserCreate(BaseModel):
    
    email:EmailStr
    username:str
    password:str
    role:str="user"

class UserResponse(BaseModel):
    
    id:int
    email:EmailStr
    username:str
   
    class Config:
        from_attributes=True

class UserLogin(BaseModel):
    email:EmailStr
    password:str  


class RefreshTokenRequest(BaseModel):
    refresh_token:str  

class ChangePasswordRequest(BaseModel):
    old_password:str
    new_password:str

class ForgetPasswordRequest(BaseModel):
    email: str                

class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str    