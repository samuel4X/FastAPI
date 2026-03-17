from datetime import timedelta

from fastapi import HTTPException, status

from app.auth.utils import create_token, verify_password
from app.auth.schemas import UserCreate
from app.auth.repository import AuthRepository
from app.core.config import settings


class UserService:

    def __init__(self, repository: AuthRepository):
        self.repository = repository

    async def get_user_by_email_service(self, email: str):
        user = await self.repository.get_user(email=email)
         
        if user is None:
           raise HTTPException(status_code=404, detail="Invalid credentials")
        
        return user
    
    async def user_exists_service(self, email:str):
        user = await self.repository.get_user(email=email)
        return True if user is not None else False
    
    async def create_user_service(self, user_data: UserCreate):
        if await self.user_exists_service(email=user_data.email):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User already exists")
        
        new_user = await self.repository.create_user(user_data=user_data)
        if new_user is None:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Error creating user")
        
        return new_user

    async def login_user_service(self, email: str, password: str):
        user = await self.get_user_by_email_service(email=email)
        if not user or not verify_password(password, user.password_hash):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

        acces_token = create_token(
            user_id=str(user.uuid),
            expires=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE)
        )

        refresh_token = create_token(
            user_id=str(user.uuid),
            token_type="refresh",
            expires=timedelta(days=settings.REFRESH_TOKEN_EXPIRE),
        )

        return {
            "message": "Login successful",
            "access_token": acces_token,
            "refresh_token": refresh_token,
            "user": {
                "email": user.email,
                "uuid": str(user.uuid)
            }
        }
