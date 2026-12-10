"""
 -- SRP: UserService handles user-related use cases. It doesn't contain SQL queries or HTTP response handling.
 - initial_balance = amount supplied during registration
 - wallet_balance  = initial_balance
 
"""

from decimal import Decimal
from typing import Callable

from sqlalchemy.exc import IntegrityError

from app.models.user import User
from app.services.uow import UnitOfWork
from app.services.exception import (
    InvalidOperationError,
    NotFoundError,
    ConflictError,
)

class UserService:
    def __init__(
        self,
        uow_factory: Callable[[], UnitOfWork] #factory function that returns a new UnitOfWork instance, [] means no arguments
    ):
        self.uow_factory = uow_factory

    async def create_user(
        self,
        name: str,
        email: str,
        initial_balance: Decimal,
    ) -> User:
        if not name.strip():
            raise InvalidOperationError("Name is required")
        
        if not initial_balance.is_finite() or initial_balance <= 0:
            raise InvalidOperationError("Initial balance must be a positive finite number")


        normalized_email = email.strip().lower()

        if not normalized_email:
            raise InvalidOperationError("Email is required")

        if not normalized_email.isascii() or '@' not in normalized_email:
            raise InvalidOperationError("Invalid email address")

        try:
            async with self.uow_factory() as uow:
                existing_user = await uow.users.get_user_by_email(normalized_email)

                if existing_user is not None:
                    raise ConflictError("User with this email already exists")

                user = User(
                    name=name.strip(),
                    email=normalized_email,
                    initial_balance=initial_balance,
                    wallet_balance=initial_balance,
                )

                uow.users.create_user(user)

                await uow.commit()

                return user
        
        except IntegrityError as e:
            """
            IntegrityError is raised when a database constraint is violated.
            This can happen if the email is not unique, or if the initial balance is not a positive finite number.
            We can handle this by rolling back the transaction and raising a ConflictError.
            """
            raise ConflictError("User with this email already exists") from e

    
    async def get_user(self, user_id: int) -> User:
        async with self.uow_factory() as uow:

            user = await uow.users.get_user_by_id(user_id)

            if user is None:
                raise NotFoundError("User not found")

            return user


