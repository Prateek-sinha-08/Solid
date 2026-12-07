from abc import ABC, abstractmethod
from app.models.order import Order

class OrderRepositoryInterface(ABC):
    @abstractmethod
    async def create_order(self, order: Order) -> None:
        """add a new order"""
        raise NotImplementedError

    @abstractmethod
    async def get_order_by_id(self, order_id: int) -> Order | None:
        """get an order by id"""
        raise NotImplementedError

    @abstractmethod
    async def get_order_by_id_for_update(self, order_id: int) -> Order | None:
        """find and lock an order by id for update to solve concurrency issues"""
        raise NotImplementedError

    @abstractmethod
    async def list_orders_by_user_id(self, user_id: int) -> list[Order]:
        """get all orders for a user by user id"""
        raise NotImplementedError
    
    @abstractmethod
    async def delete_order(self, order: Order) -> None:
        """delete an order"""
        raise NotImplementedError