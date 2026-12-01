"""
1. Lock the user row.
2. Lock the order row.
3. Verify that the order belongs to the user.
4. Verify that the order is pending.
5. Verify that no payment already exists.
6. Check the wallet balance.
7. Deduct the full order amount.
8. Change order status to paid.
9. Create one payment record.
10. Commit all changes.
"""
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
    def __init__(
        self, 
        uow_factory: Callable[[], UnitOfWork]
    ):
        self.uow_factory = uow_factory

    async def pay_order(
        self,
        user_id: int,
        order_id: int,
    ) -> Payment:
        
        try:
            async with self.uow_factory() as uow:

                #1. lock the user's wallet row first.
                user = await uow.users.get_user_by_id_for_update(user_id)

                if user is None:
                    raise NotFoundError(f"User not found.")

                #2. lock the order row.
                order = await uow.orders.get_order_by_id_for_update(order_id)

                if order is None or order.user_id != user_id:
                    raise NotFoundError(f"Order not found.")

                #3. order must be pending.
                if order.status != "pending":
                    raise ConflictError(f"Cannot pay a completed order.")

                #4. protect against duplicate payment records.
                existing_payment = await uow.payments.get_payment_by_order_id(order_id)

                if existing_payment is not None:
                    raise ConflictError(f"Payment already exists for this order.")

                #5. always use the complete order price.
                price = order.total_price

                if price <= 0:
                    raise InvalidOperationError(f"Order price must be a positive number.")

                #6. check wallet balance.
                if user.wallet_balance < price:
                    raise InsufficientBalanceError(f"Insufficient balance.")

                #7. deduct the full order amount.
                user.wallet_balance -= price

                #8. change order status to paid.
                order.status = "paid"

                #9. create one payment record.
                payment = Payment(
                    order_id=order_id,
                    amount=price,
                ) #order_id is the foreign key to the order table.

                uow.payments.create_payment(payment) #creates the payment record in the database.
                
                #10. commit all changes.
                await uow.commit()

                return payment

        except IntegrityError as e:
            raise ConflictError(
                "Payment could not be recorder because of a "
                "database contstraint conflict."
            ) from e

        
    async def get_payment_history(
        self,
        user_id: int,
    ) -> list[Payment]:
        async with self.uow_factory() as uow:
            user = await uow.users.get_user_by_id(user_id)

            if user is None:
                raise NotFoundError(f"User not found.")

            payments = await uow.payments.list_payments_by_user_id(user_id)

            return payments


