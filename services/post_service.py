from models.post_model import Post
from  schemas.post_schema import PostCreate,PostResponse
from sqlalchemy.orm import Session
from fastapi import HTTPException

def create_post_service(post:PostCreate,db:Session,user_id:int):
    new_post=Post(
        title=post.title,
        content=post.content,
        user_id=user_id
    )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

def get_all_posts_service(db:Session):
    return db.query(Post).all()

def get_my_posts_service(
        db:Session,
        user_id: int
):
    return db.query(Post).filter(
        Post.user_id==user_id
    ).all()

def update_post_service(
        post_id:int,
        post:PostCreate,
        db:Session,
        user_id:int
):
    existing_post=db.query(Post).filter(
        Post.id==post_id
    ).first()
    if not existing_post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )
    if existing_post.user_id != user_id:
        raise HTTPException(
            status_code=403,
            detail="You can update only your own posts"
        )

    existing_post.title = post.title
    existing_post.content = post.content
    db.commit()
    db.refresh(existing_post)
    return existing_post


def delete_post_service(
        post_id: int,
        db: Session,
        user_id: int
):
    existing_post = db.query(Post).filter(
        Post.id==post_id
    ).first()
    if not existing_post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )
    if existing_post.user_id != user_id:
        raise HTTPException(
            status_code=403,
            detail="You can delete only your own posts"
        )
    db.delete(existing_post)
    db.commit()
    return{
        "message": "Post deleted successfully"
    }