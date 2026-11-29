from abc import ABC, abstractmethod
from app.models.payment import Payment

class PaymentRepositoryInterface(ABC):
    @abstractmethod
    async def create_payment(self, payment: Payment) -> None:
        """add a new payment"""
        raise NotImplementedError

    @abstractmethod
    async def get_by_order_id(self, order_id: int) -> Payment | None:
        """get a payment of the order by order id"""
        raise NotImplementedError

    @abstractmethod
    async def list_by_user_id(self, user_id: int) -> list[Payment]:
        """get all payments of the user by user id"""
        raise NotImplementedError