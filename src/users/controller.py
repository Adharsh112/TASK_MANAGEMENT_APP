from fastapi import HTTPException
from src.users.dtos import UserSchmea
from src.users.models import UserModel
from sqlalchemy.orm import Session
from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

def get_password_hash(password):
    return password_hash.hash(password)

def register(body: UserSchmea, db: Session):
    
    is_user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if is_user:
        raise HTTPException(400,"username already exist...")
    
    is_email = db.query(UserModel).filter(UserModel.email == body.email).first()
    if is_email:
        raise HTTPException(400, "email already exist...")

    password = get_password_hash(body.password)

    new_user = UserModel(
        name = body.name,
        username = body.username,
        hash_password = password,
        email = body.email
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user
