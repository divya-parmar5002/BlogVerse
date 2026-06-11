from fastapi import FastAPI
from database.connection import engine,Base
from models.user_model import User
from models.post_model import Post
from models.comment_model import Comment
from routes.user_route import router_user
from routes.post_route import router_post
from routes.comment_route import router_comment
from routes.auth_route import router_registered
app=FastAPI()
app.include_router(router_user)
app.include_router(router_post)
app.include_router(router_comment)
app.include_router(router_registered)
Base.metadata.create_all(bind=engine)