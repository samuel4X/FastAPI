from datetime import timedelta
from fastapi import HTTPException, status

from app.auth.utils import decode_token, create_token, validate_refresh_token, verify_password
from app.auth.schemas import LoginResponse, TokenResponse, UserCreate
from app.auth.repository import AuthRepository
from app.core.config import settings
from app.db.redis import redis_client


class UserService:

    def __init__(self, repository: AuthRepository, redis_client= redis_client):
        self.repository = repository
        self.redis = redis_client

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

        access_token = create_token(
            user_id=str(user.uuid),
            user_email=user.email,
            expires=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE)
        )

        refresh_token = create_token(
            user_id=str(user.uuid),
            user_email=user.email,
            token_type="refresh",
            expires=timedelta(days=settings.REFRESH_TOKEN_EXPIRE),
        )

        payload = decode_token(refresh_token)
        jti = payload["jti"]

        await self.redis.set(
            f"refresh:{jti}",
            str(user.uuid),
            ex=settings.REFRESH_TOKEN_EXPIRE * 86400
        )

        return LoginResponse(
            message= "Login successful",
                access_token=access_token,
                refresh_token=refresh_token,
                user={
                    "email": user.email,
                    "uuid": str(user.uuid)
                }
        )
    
    async def refresh_token_service(self, token: dict):
        
        payload = await validate_refresh_token(token, self.redis)

        user_email = payload.get("email")
        old_jti = payload.get("jti")

        await self.redis.delete(f"refresh:{old_jti}")

        new_access_token = create_token(
            user_id=payload.get("sub"),
            user_email=user_email,
            token_type="access",
            expires=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE)
        )
        new_refresh_token = create_token(
            user_id=payload.get("sub"),
            user_email=user_email,
            token_type="refresh",
            expires=timedelta(days=settings.REFRESH_TOKEN_EXPIRE),
        )
    
        new_payload = decode_token(new_refresh_token)
        new_jti = new_payload["jti"]

        await self.redis.set(
            f"refresh:{new_jti}",
            user_email,
            ex=settings.REFRESH_TOKEN_EXPIRE * 86400
        )

        if not user_email:
            raise HTTPException(status_code=401, detail="Invalid token")

        user = await self.get_user_by_email_service(user_email)
        if not user:
            raise HTTPException(status_code=401, detail="Invalid user")

        return TokenResponse (            
            access_token= new_access_token,
            refresh_token= new_refresh_token
        )
