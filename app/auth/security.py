from fastapi import Depends
from fastapi.security import HTTPBearer

from app.auth.utils import decode_token, validate_access_token, validate_refresh_token

security = HTTPBearer()

def get_current_user(credentials=Depends(security)):
    token = credentials.credentials

    validate_access_token(token)
    return decode_token(token)
