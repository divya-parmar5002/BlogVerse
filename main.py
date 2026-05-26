from fastapi import FastAPI
from database.connection import engine,Base
from models.user_model import User


app=FastAPI()
Base.metadata.create_all(bind=engine)