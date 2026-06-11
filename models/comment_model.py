from sqlalchemy import Column,Integer,String,ForeignKey
from database.connection import Base
from sqlalchemy.orm import relationship

class Comment(Base):
    __tablename__='comments'
    id=Column(Integer,primary_key=True,index=True)
    message=Column(String,nullable=False)
    user_id=Column(Integer,ForeignKey("user.id"))
    post_id=Column(Integer,ForeignKey('posts.id'))
    owner=relationship('User',back_populates='comments')
    posts=relationship('Post',back_populates='comments')
