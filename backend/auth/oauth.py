from fastapi.security import OAuth2PasswordBearer
from dependencies import get_db
from sqlalchemy.orm import Session
from fastapi import Depends
from auth.jwt_handler import verify_token
from models.user import UserTable
from services.user_service import  get_user_by_id
oauth_scheme=OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(db:Session=Depends(get_db), token:str=Depends(oauth_scheme)):
    token_data = verify_token(token)
    user = get_user_by_id(db, token_data)
    if not user:
        raise ValueError("User Not Found.")
    return user