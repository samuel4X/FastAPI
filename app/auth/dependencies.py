from fastapi.params import Depends
from redis import Redis
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.dependencies import get_db_session
from app.db.redis import redis_client
from app.auth.repository import AuthRepository
from app.auth.service import UserService

async def get_repository(session: AsyncSession = Depends(get_db_session)):
    return AuthRepository(session=session)

async def get_redis():
    return redis_client

async def get_user_service(repository: AuthRepository = Depends(get_repository), redis_client = Depends(get_redis)):
    return UserService(repository=repository, redis_client=redis_client)
