from fastapi.security import OAuth2PasswordBearer
Oauth2_schema=OAuth2PasswordBearer(
    tokenUrl="login"
)