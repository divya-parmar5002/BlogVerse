from sqlalchemy import Column,Integer,String,ForeignKey
from database.connection import Base
from sqlalchemy.orm import relationship
class Post(Base):
    __tablename__="posts"
    id=Column(Integer,primary_key=True,index=True)
    title=Column(String,nullable=False)
    content=Column(String,nullable=False)
    user_id=Column(Integer,ForeignKey("user.id"))
    owner=relationship("User",back_populates="posts")
    comments=relationship("Comment",back_populates='posts')