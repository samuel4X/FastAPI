import uuid

from pydantic import BaseModel, Field

class UserCreate(BaseModel):
    username: str = Field(max_length=10)
    password: str = Field(min_length=8, max_length=64)
    email: str

class User(BaseModel): 
    uuid:  uuid.UUID
    username: str
    password_hash: str = Field(exclude=True)
    email: str
    full_name: str | None = None

class UserLogin(BaseModel):
    email: str
    password: str
class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str 

class LoginResponse(BaseModel):
    message: str
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user: dict