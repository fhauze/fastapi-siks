from passlib.context import CryptContext
from jose import jwt, JWTError
from settings.config import settings
from datetime  import datetime, timedelta

pwd_context = CryptContext(schemes=['bcrypt'], bcrypt__ident="2y", deprecated='auto')

def verify_password(plain_password:str, hashed_password:str):
    print(plain_password)
    print(hashed_password)
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password:str):
    return pwd_context.hash(password)

# def hash_password(password: str) -> str:
#     return pwd_context.hash(password)

def create_access_token(data:dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes = settings.ACCESS_TOKEN_EXPIRE_MINUTS)
    to_encode.update({"exp":expire})
    encode_jwt = jwt.encode(to_encode,settings.SECRET_KEY,algorithm=settings.ALGORITHM)
    return encode_jwt
def decode_token(token:str):
    try:
        payload = jwt.decode(token,settings.SECRET_KEY, algorithms=settings.ALGORITHM)
        return payload
    except JWTError:
        return None