from fastapi import APIRouter
from operations.User import users,user, user_by_email, insert_user, delete_user
from pydantic import EmailStr, ValidationError
from models.User import User, UserCreate
from fastapi.security import OAuth2PasswordRequestForm
from fastapi import Depends, HTTPException, status
from services.auth import create_access_token, verify_password
from settings.dependencies import get_current_user
from operations.User import user_by_username

route = APIRouter()

@route.post('/auth/token')
async def login_token(form_data: OAuth2PasswordRequestForm = Depends()):
    # if form_data.username != 'test' or form_data.password != 'test':
    #     raise HTTPException(
    #         status_code=status.HTTP_401_UNAUTHORIZED,
    #         detail="Incorrect username or password",
    #         headers={"WWW-Authenticate": "Bearer"},
    #     )
    
    if form_data.username is None or form_data.password is None:
         raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user = user_by_username(form_data.username)
    print(user)
    if not user or not verify_password(form_data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token = create_access_token(
        data = {"sub" : form_data.username}
    )
    
    return {"access_token": access_token, "token_type":"bearer"}

@route.get("/users")
def get_users(current_user:str = Depends(get_current_user)):
    return users()

@route.get('/user/{id}')
def get_user(id:int):
    return user(id)

@route.get('/user/email/{email}')
def get_user_by_email(email:EmailStr):
    user = user_by_email(email)
    if not user:
        raise {"error":"user not found"}
    return user

@route.post('/user/create')
def post_inser_user(user:UserCreate):
    new_user = insert_user(user)
    return {
        "message": "success",
        "data": new_user
    }
    
@route.delete('/user/delete/{id}')
def set_delete_user(id:int):
    return delete_user(id)

