from fastapi import HTTPException, status
import jwt
import uuid
from datetime import datetime, timezone
from datetime import timedelta
from passlib.context import CryptContext

from app.core.config import settings

password_context = CryptContext(
    schemes=['bcrypt']
)

def generate_password_hash(password: str) -> str:
    return password_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_context.verify(plain_password, hashed_password)

def create_token(
    user_id: str,
    user_email: str = None,
    expires: timedelta = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE),
    token_type: str = "access"
) -> str:

    payload = {
        "sub": user_id,
        "email": user_email,
        "type": token_type,
        "exp": datetime.now(timezone.utc) + expires,
        "jti": str(uuid.uuid4())
    }

    return jwt.encode(
        payload=payload,
        key=settings.JWT_SECRET_KEY,
        algorithm=settings.ALGORITHM,
    )

def decode_token(token: str) -> dict:
    return jwt.decode(
        jwt=token,
        key=settings.JWT_SECRET_KEY,
        algorithms=[settings.ALGORITHM],
    )

async def validate_access_token(token: str) -> dict:
    try:
        payload = decode_token(token)

        if payload.get("type") != "access":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token type"
            )

        return payload

    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token expired"
        )

    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )

async def validate_refresh_token(token: str, redis) -> dict:
    try:
        payload = decode_token(token)

        if payload.get("type") != "refresh":
            raise HTTPException(status_code=401, detail="Invalid token type")
        
        jti = payload["jti"]

        exists = await redis.get(f"refresh:{jti}")
        if not exists:
            raise HTTPException(401, "Token revoked or reused")

        return payload

    except jwt.ExpiredSignatureError:
        raise HTTPException(401, "Refresh token expired")

    except jwt.InvalidTokenError:
        raise HTTPException(401, "Invalid refresh token")