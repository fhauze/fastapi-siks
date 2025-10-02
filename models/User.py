from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    username: str
    password: str
    
class User(BaseModel):
    id:int
    full_name:str
    email:str
    username:str
    password:str
    
    class Config:
        orm_mode =True
        extra = "ignore"