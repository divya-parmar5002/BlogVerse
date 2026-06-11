from services.post_service import create_post_service,get_all_posts_service,get_my_posts_service,update_post_service,delete_post_service
from schemas.post_schema import PostCreate,PostResponse
from fastapi import APIRouter,Depends,status
from sqlalchemy.orm import Session
from dependencies.database import get_db
from dependencies.current_user import get_current_user
from models.post_model import Post

router_post=APIRouter(
    prefix='/blog',
    tags=["Post"]
)


@router_post.post("/")
def create_post(post:PostCreate,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
  return create_post_service(post,db,current_user.id)

@router_post.get("/",response_model=list[PostResponse])
def get_all_post(db:Session=Depends(get_db)):
    return get_all_posts_service(db)

@router_post.get("/my-posts")
def get_my_posts(
   db:Session=Depends(get_db),
   current_user=Depends(get_current_user)
):
   return get_my_posts_service(
      db,
      current_user.id
   )

@router_post.put("/{post_id}")
def update_post(
   post_id:int,
   post:PostCreate,
   db:Session=Depends(get_db),
   current_user = Depends(get_current_user)
):
   return update_post_service(
      post_id,
      post,
      db,
      current_user.id
   )

@router_post.delete("/{post_id}")
def delete_post(
   post_id:int,
   db:Session=Depends(get_db),
   current_user=Depends(get_current_user)
):
   return delete_post_service(
      post_id,
      db,
      current_user.id
   )



