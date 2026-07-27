from fastapi import APIRouter, Depends,status
from sqlalchemy.orm import Session
from src.users.dtos import UserSchmea, UserResponseSchema
from src.utils.db import get_db
from src.users import controller

user_routes = APIRouter(prefix="/user")

@user_routes.post("/register", response_model= UserResponseSchema, status_code= status.HTTP_201_CREATED)
def register(body:UserSchmea, db:Session = Depends(get_db)):
    return controller.register(body, db)
