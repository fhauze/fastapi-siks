import psycopg2
from psycopg2 import extras
from dotenv import load_dotenv
import os

class Connection:
    def __init__(self):
        load_dotenv()
        self.db = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            user= os.getenv("DB_TYPE"),
            password=os.getenv("DB_PASSWORD"),
            dbname=os.getenv("DB_NAME"),
            port=os.getenv("DB_PORT"),
        )
        
    def cursor(self):
        return self.db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    
    def close(self):
        self.db.close()
        
    def commit(self):
        self.db.commit()
    def rollback(self):
        self.db.rollback()