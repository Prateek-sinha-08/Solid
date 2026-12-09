"""Wallet payment use cases for orders."""

from typing import Callable

from sqlalchemy.exc import IntegrityError

from app.models.payment import Payment
from app.services.uow import UnitOfWork
from app.services.exception import (
    ConflictError,
    InsufficientBalanceError,
    InvalidOperationError,
    NotFoundError,
)


class PaymentService:
    """
    Pays for pending orders from the user's wallet.

    Concurrency: locks user row then order row; duplicate payments
    blocked by app check + UNIQUE(order_id) on payments.
    """

    def __init__(self, uow_factory: Callable[[], UnitOfWork]) -> None:
        self._uow_factory = uow_factory

    async def pay_order(self, user_id: int, order_id: int) -> Payment:
        """
        Deduct wallet balance and mark order paid.

        Args:
            user_id: Payer (must own the order).
            order_id: Pending order to pay.

        Returns:
            Created Payment row.
        """
        try:
            async with self._uow_factory() as uow:
                user = await uow.users.get_user_by_id_for_update(user_id)
                if user is None:
                    raise NotFoundError("User not found")

                order = await uow.orders.get_order_by_id_for_update(order_id)
                if order is None or order.user_id != user_id:
                    raise NotFoundError("Order not found")

                if order.status != "pending":
                    raise ConflictError("Only pending orders can be paid")

                if await uow.payments.get_payment_by_order_id(order_id) is not None:
                    raise ConflictError("Payment already exists for this order")

                amount = order.total_price
                if amount <= 0:
                    raise InvalidOperationError("Order total must be positive")

                if user.wallet_balance < amount:
                    raise InsufficientBalanceError("Insufficient balance")

                user.wallet_balance -= amount
                order.status = "paid"

                payment = Payment(order_id=order_id, amount=amount)
                await uow.payments.create_payment(payment)

                await uow.commit()
                return payment

        except IntegrityError as exc:
            raise ConflictError(
                "Payment could not be recorded due to a database constraint conflict"
            ) from exc

    async def get_payment_history(self, user_id: int) -> list[Payment]:
        """List payments for all orders owned by the user."""
        async with self._uow_factory() as uow:
            if await uow.users.get_user_by_id(user_id) is None:
                raise NotFoundError("User not found")
            return await uow.payments.list_payments_by_user_id(user_id)