from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.order import Order
from app.repo.interface.order_repository import OrderRepositoryInterface

class OrderRepository(OrderRepositoryInterface):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_order(self, order: Order) -> None:
        self.session.add(order)
        await self.session.flush() #flush executes insert and makes generated o_id available without commiting the transaction.

    async def get_order_by_id(self, order_id: int) -> Order | None:
        query = select(Order).where(Order.order_id == order_id)

        res = await self.session.execute(query)

        return res.scalar_one_or_none()

    async def get_order_by_id_for_update(self, order_id: int) -> Order | None:
        query = select(Order).where(Order.order_id == order_id).with_for_update()

        res = await self.session.execute(query)

        return res.scalar_one_or_none()

    async def list_orders_by_user_id(self, user_id: int) -> list[Order]:
        query = select(Order).where(Order.user_id == user_id).order_by(Order.created_at.desc())

        res = await self.session.execute(query)

        return list(res.scalars().all())

    async def delete_order(self, order: Order) -> None:
        await self.session.delete(order)