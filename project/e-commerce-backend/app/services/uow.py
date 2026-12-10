#DIP - Dependency Inversion Principle
"""
Defines which repo are inside a transaction
"""

from abc import ABC, abstractmethod
from app.repo.interface import (
    UserRepositoryInterface,
    PaymentRepositoryInterface,
    OrderRepositoryInterface,
    OrderItemsRepositoryInterface,
    ProductRepositoryInterface,
)

""" 
THis interface gives us access to uow.users, uow.orders, uow.payments, it doesn't need to know how repo are constructed or what's inside them.


"""

class UnitOfWork(ABC):
    @property
    @abstractmethod
    def users(self) -> UserRepositoryInterface:
        raise NotImplementedError

    @property
    @abstractmethod
    def orders(self) -> OrderRepositoryInterface:
        raise NotImplementedError

    @property
    @abstractmethod
    def payments(self) -> PaymentRepositoryInterface:
        raise NotImplementedError

    @property
    @abstractmethod
    def order_items(self) -> OrderItemsRepositoryInterface:
        raise NotImplementedError

    @property
    @abstractmethod
    def products(self) -> ProductRepositoryInterface:
        raise NotImplementedError

    @abstractmethod
    async def __aenter__(self): #this runs when entering -> 'async with' block
        raise NotImplementedError

    @abstractmethod 
    async def __aexit__( #this runs when exiting -> 'async with' block clean up any session and roll back any uncommitted transactions
        self, exc_type, exc_value, traceback,
    ) -> None:
        raise NotImplementedError

    @abstractmethod
    async def commit(self) -> None:
        raise NotImplementedError