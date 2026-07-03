from passlib.context import CryptContext

pwd_content=CryptContext(schemes=["bcrypt"], deprecated="auto")

def pwd_verify(password:str, hashed_pwd:str):
    return pwd_content.verify(password, hashed_pwd)

def hash_pwd(password:str):
    return pwd_content.hash(password)