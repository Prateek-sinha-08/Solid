from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from app.repo.interface.user_repository import UserRepositoryInterface

class UserRepository(UserRepositoryInterface):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_user(self, user: User) -> None:
        self.session.add(user)  #adds the user to the session and marks it as an added entity, doesn't commit.

    async def get_user_by_id(self, user_id: int) -> User | None:
        query = select(User).where(User.user_id == user_id)

        res = await self.session.execute(query)

        return res.scalar_one_or_none()
    
    async def get_user_by_id_for_update(self, user_id: int) -> User | None:
        query = select(User).where(User.user_id == user_id).with_for_update() #generates a row-locking query on supported databases, including PostgreSQL.

        res = await self.session.execute(query)

        return res.scalar_one_or_none()

    async def get_user_by_email(self, email: str) -> User | None:
        query = select(User).where(User.email == email) 

        res = await self.session.execute(query)

        return res.scalar_one_or_none()

    