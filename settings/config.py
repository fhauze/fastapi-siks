from pydantic_settings import BaseSettings

class settings(BaseSettings):
    SECRET_KEY:str
    # ALGORITHM:str
    ALGORITHM: str = "HS256"  # Tambahkan field yang diperlukan
    db_host: str
    db_name: str
    db_port: str
    db_password: str
    db_type: str
    ACCESS_TOKEN_EXPIRE_MINUTS:int =30
    class Config:
        env_file = ".env"
settings = settings()