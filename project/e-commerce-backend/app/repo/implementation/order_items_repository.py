from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.orderitems import OrderItems
from app.repo.interface.order_items_repository import OrderItemsRepositoryInterface

class OrderItemsRepository(OrderItemsRepositoryInterface):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def list_by_order_id(self, order_id: int) -> list[OrderItems]:
        query = select(OrderItems).where(OrderItems.order_id == order_id)

        res = await self.session.execute(query)

        return list(res.scalars().all())
