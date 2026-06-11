from pydantic import BaseModel
from typing import List

class CommentCreate(BaseModel):
    message:str
    user_id:int
    post_id:int


class CommentResponse(BaseModel):
    id:int
    message:str
    user_id:int
    post_id:int
    class Config:
        from_attributes=True

