from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.payment import Payment
from app.models.order import Order
from app.repo.interface.payment_repository import PaymentRepositoryInterface

class PaymentRepository(PaymentRepositoryInterface):
    def __init__(self, session: AsyncSession):
        self.session = session  #session is the database session object, it's used to execute queries and commit changes.

    async def create_payment(self, payment: Payment) -> None:
        self.session.add(payment)

    async def get_payment_by_order_id(self, order_id: int) -> Payment | None:
        query = select(Payment).where(Payment.order_id == order_id)

        res = await self.session.execute(query)

        return res.scalar_one_or_none()

    async def list_payments_by_user_id(self, user_id: int) -> list[Payment]:
        query = select(Payment).join(Order, Payment.order_id == Order.order_id).where(Order.user_id == user_id).order_by(Payment.created_at.desc())

        res = await self.session.execute(query)

        return list(res.scalars().all())
