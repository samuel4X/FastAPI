from fastapi import APIRouter, Depends, status

from app.auth.dependencies import get_user_service
from app.auth.schemas import UserCreate, User, UserLogin, TokenResponse, LoginResponse
from app.auth.security import get_refresh_token
from app.auth.service import UserService

auth_router = APIRouter(prefix="/auth")


@auth_router.post(
        "/signup", 
        response_model=User,
        status_code=status.HTTP_201_CREATED)
async def signup(
    user_data: UserCreate,
    user_service: UserService = Depends(get_user_service)
):
    new_user = await user_service.create_user_service(user_data=user_data)
    return new_user    

@auth_router.post("/login", response_model=LoginResponse)
async def login(
    login_data: UserLogin,
    user_service: UserService = Depends(get_user_service)
):
    login_user = await user_service.login_user_service(login_data.email, login_data.password)
    return login_user

@auth_router.post("/refresh", response_model=TokenResponse)
async def refresh(
    refresh_token_payload: dict = Depends(get_refresh_token),
    user_service: UserService = Depends(get_user_service)
):
    return await user_service.refresh_token_service(refresh_token_payload)
