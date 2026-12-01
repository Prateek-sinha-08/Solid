from abc import ABC, abstractmethod
from app.models.user import User

class UserRepositoryInterface(ABC):

    @abstractmethod
    async def create_user(self, user: User) -> None:
        """add a new user"""
        raise NotImplementedError

    @abstractmethod
    async def get_user_by_id(self, user_id: int) -> User | None:
        """get a user by id"""
        raise NotImplementedError

    @abstractmethod
    async def get_user_by_id_for_update(self, user_id: int) -> User | None:
        """find and lock a user by id for update"""
        raise NotImplementedError

    @abstractmethod
    async def get_user_by_email(self, email: str) -> User | None:
        """get a user by email"""
        raise NotImplementedError

    

    