from services.comment_service import Create_comment_service,get_all_comment_service
from schemas.comment_schema import CommentResponse,CommentCreate
from fastapi import APIRouter,Depends,status
from sqlalchemy.orm import Session
from dependencies.database import get_db

router_comment=APIRouter(
    prefix='/comments',
    tags=["Comment"]
)

@router_comment.post("/",response_model=CommentResponse,status_code=status.HTTP_201_CREATED)
def create_comment(comment:CommentCreate,db:Session=Depends(get_db)):
    return Create_comment_service(comment,db)

@router_comment.get("/",response_model=list[CommentResponse])
def get_all_comment(db:Session=Depends(get_db)):
    return get_all_comment_service(db)