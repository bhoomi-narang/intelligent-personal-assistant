from datetime import datetime, timedelta, timezone
from typing import Optional
from jose import jwt, JWTError
from config import settings

def create_access_token(data:dict, expires_delta:Optional[timedelta]=None):
    to_encode = data.copy()
    if expires_delta:
        expire = expires_delta + datetime.now(timezone.utc)
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp":expire})
    jwt_encode = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return jwt_encode


def verify_token(token:str):
    try:
        payload=jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        id:int=payload.get("sub")
        if id is None:
            raise ValueError("Invalid token")
        return id
    except JWTError:
        raise ValueError("Invaid token")
        

