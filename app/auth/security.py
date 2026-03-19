from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from app.auth.utils import validate_access_token

security = HTTPBearer()

async def get_current_user(credentials=Depends(security)) -> dict:
    token = credentials.credentials
    payload = await validate_access_token(token)
    return payload

async def get_refresh_token(credentials: HTTPAuthorizationCredentials = Depends(security)) -> str:
    return credentials.credentials
