from pydantic import BaseModel
from typing import List
from schemas.user_schema import UserResponse

class PostCreate(BaseModel):
    
    title:str
    content:str
    

   
class PostResponse(BaseModel):
    id:int
    title:str
    content:str
    user_id:int
    owner:UserResponse
    class Config:
        from_attributes=True

