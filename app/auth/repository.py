from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.utils import generate_password_hash
from app.auth.models import User
from app.auth.schemas import UserCreate


class AuthRepository:


    def __init__(self, session: AsyncSession):
        self.session = session


    async def get_user(self, email: str)-> User:
        user = await self.session.execute(
            select(User).where(User.email == email)
        )

        return user.scalars().first()

    async def create_user(self, user_data: UserCreate) -> User:
        # we need to convert the user_data to a dict because the UserCreate is a pydantic model and we need to convert it to a dict to create a new User instance
        user_dict = user_data.model_dump()
        user_dict["password_hash"] = generate_password_hash(password=user_dict.pop("password"))
        new_user = User(**user_dict)
        self.session.add(new_user)
        await self.session.commit()
        await self.session.refresh(new_user)
        return new_user