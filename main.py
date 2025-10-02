from typing import Union
from models.User import User
from fastapi import FastAPI
from router import route

app = FastAPI(
    title="User API",
    description="Demo integrasi psycopg2 + FastAPI + Swagger",
    version="1.0.0",
    swagger_ui_parameters={"syntaxHighlight": {"theme": "obsidian"}}
)

app.include_router(route)
@app.get('/')
def index():
    return {"message": "Hello World"}
