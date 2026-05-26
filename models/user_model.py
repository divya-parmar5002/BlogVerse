from sqlalchemy import Column,Integer,String
from database.connection import Base

class User(Base):
    __tablename__='user'
    id=Column(Integer,primary_key=True,index=True)
    email=Column(String,nullable=False)
    username=Column(String,nullable=False)
    password=Column(String,nullable=False)