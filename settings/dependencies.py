from fastapi.security import OAuth2PasswordBearer
from services.auth import decode_token
from fastapi import Depends, HTTPException, status

oauth_scheme = OAuth2PasswordBearer(tokenUrl="token")

async def get_current_user(token:str = Depends(oauth_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Credential tidak valid",
        headers={"WWW-Authenticate":"Bearer"}
    )
    
    payload = decode_token(token)
    
    if payload is None:
        raise credentials_exception
    username:str = payload.get("sub")
    if username is None:
        raise credentials_exception
    return username
    