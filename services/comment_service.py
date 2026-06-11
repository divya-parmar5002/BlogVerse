from models.comment_model import Comment
from schemas.comment_schema import CommentCreate,CommentResponse
from sqlalchemy.orm import Session

def Create_comment_service(comment:CommentCreate,db:Session):
    new_comment=Comment(
        message=comment.message,
        user_id=comment.user_id,
        post_id=comment.post_id
    )
    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)
    return new_comment

def get_all_comment_service(db:Session):
    return db.query(Comment).all()
