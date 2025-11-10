from db.Connection import Connection
from models.User import User, UserCreate
from services.auth import get_password_hash
def users():
    db = Connection()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()
    cursor.close()
    db.close()
    return [User(**row) for row in rows]

def user(user_id):
    db = Connection()
    cursor = db.cursor()
    cursor.execute("Select * from users where id =%s",(user_id,))
    row = cursor.fetchone()
    cursor.close()
    db.close()
    if row:
        return User(**row)
    return None

def user_by_email(email:str):
    db = Connection()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE email =%s", (email,))
    row = cursor.fetchone()
    cursor.close()
    db.close()
    if row:
        return User(**row)
    return None

def user_by_username(username:str):
    print("USERNAME :" + username)
    db= Connection()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE username =%s", (username,))
    row = cursor.fetchone()
    print(row)
    cursor.close()
    db.close()
    if row:
        return User(**row)
    return None
    
def insert_user(user: UserCreate):
    db = Connection()
    cursor = db.cursor()
    try:
        cursor.execute(
            """
            INSERT INTO users (full_name, email, username, password) 
            VALUES (%s, %s, %s, %s)
            RETURNING id, full_name, email, username
            """,
            (user.full_name, user.email, user.username, get_password_hash(user.password))
        )
        
        new_user = cursor.fetchone() 
        db.commit()

        if new_user:
            colnames = [desc[0] for desc in cursor.description]
            return {"message": "success", "data": dict(zip(colnames, new_user))}
        else:
            return {"message": "failed", "data": None}
    except Exception as e:
        db.rollback()
        return {"message": "error", "error": str(e)}
    finally:
        cursor.close()
        db.close()
        
def delete_user(user_id):
    db = Connection()
    cursor = db.cursor()
    cursor.execute("DELETE FROM users WHERE id=%s", (user_id,))
    db.commit()
    cursor.close()
    db.close()
