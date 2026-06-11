from sqlalchemy import Column,Integer,String
from database.connection import Base
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__='user'
    id=Column(Integer,primary_key=True,index=True)
    email=Column(String,nullable=False)
    username=Column(String,nullable=False)
    hashed_password=Column(String,nullable=False)
    posts=relationship("Post",back_populates='owner')
    comments=relationship('Comment',back_populates="owner")
    role=Column(String,nullable=False,default="user")


