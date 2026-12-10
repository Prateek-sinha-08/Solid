from abc import ABC, abstractmethod
from app.models.orderitems import OrderItems

class OrderItemsRepositoryInterface(ABC):
    @abstractmethod
    async def list_by_order_id(self, order_id: int) -> list[OrderItems]:
        """
        return all line items for an order.
        """
        raise NotImplementedError

    