from fastapi.params import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.dependencies import get_db_session
from app.auth.repository import AuthRepository
from app.auth.service import UserService

def get_repository(session: AsyncSession = Depends(get_db_session)):
    return AuthRepository(session=session)

def get_user_service(repository: AuthRepository = Depends(get_repository)):
    return UserService(repository=repository)

