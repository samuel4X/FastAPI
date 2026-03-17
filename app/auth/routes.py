from fastapi import APIRouter, Depends, status

from app.auth.dependencies import get_user_service
from app.auth.schemas import UserCreate, User, UserLogin
from app.auth.service import UserService

auth_router = APIRouter(prefix="/auth")


@auth_router.post(
        "/signup", 
        response_model= User,
        status_code=status.HTTP_201_CREATED)
async def signup(
    user_data: UserCreate,
    user_service: UserService = Depends(get_user_service)
    ):
    
    new_user = await user_service.create_user_service(user_data=user_data)
    return new_user    

@auth_router.post("/login")
async def login(
    login_data: UserLogin,
    user_service: UserService = Depends(get_user_service)
    ):
    login_user = await user_service.login_user_service(login_data.email, login_data.password)
    return login_user