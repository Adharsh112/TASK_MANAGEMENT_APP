from pydantic import BaseModel

class UserSchmea(BaseModel):
    name : str
    username : str
    password : str
    email : str

class UserResponseSchema(BaseModel):
    id: int
    name: str
    username: str
    email: str
