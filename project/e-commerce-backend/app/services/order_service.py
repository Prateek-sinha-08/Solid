from decimal import Decimal
from typing import Callable

from app.models.order import Order
from app.services.uow import UnitOfWork
from app.services.exception import (
    InvalidOperationError,
    NotFoundError,
    ConflictError,
)

class OrderService:
    def __init__(
        self,
        uow_factory: Callable[[], UnitOfWork] #factory function that returns a new UnitOfWork instance, [] means no arguments
    ):
        self.uow_factory = uow_factory

    async def create_order(
        self,
        order_id: int,
        user_id: int,
        product_name: str,
        quantity: int,
        unit_price: Decimal,
    ) -> Order:

        if not product_name.strip():
            raise InvalidOperationError("Product name cannot be empty")

        if quantity <= 0:
            raise InvalidOperationError("Quantity must be greater than zero.")

        if not unit_price.is_finite() or unit_price <= 0:
            raise InvalidOperationError("Unit price must be a positive finite number.")

        async with self.uow_factory() as uow:
            user = await uow.users.get_by_id(user_id)

            if user is None:
                raise NotFoundError(f"User not found.")

            total_price = unit_price * quantity

            order = Order(
                order_id=order_id,
                user_id=user_id,
                # product_name=product_name,
                # quantity=quantity,
                # unit_price=unit_price,
                total_price=total_price,
                status="pending",
            )

            await uow.orders.create_order(order)

            await uow.commit()

            return order
        
    async def get_order(
        self,
        user_id: int,
        order_id: int,
    ) -> Order:

        async with self.uow_factory() as uow:

            order = await uow.orders.get_order_by_id(order_id)

            if order is None or order.user_id != user_id:
                raise NotFoundError(f"Order not found.")

            return order


    async def list_orders(
        self,
        user_id: int,
    ) -> list[Order]:

        async with self.uow_factory() as uow:

            user = await uow.users.get_by_id(user_id)

            if user is None:
                raise NotFoundError(f"User not found.")

            orders = await uow.orders.list_orders_by_user_id(user_id)

            return orders

    async def delete_order(
        self,
        user_id: int,
        order_id: int,
    ) -> None:

        async with self.uow_factory() as uow:
            order = await uow.orders.get_order_by_id_for_update(order_id)

            if order is None or order.user_id != user_id:
                raise NotFoundError(f"Order not found.")

            if order.status != "pending":
                raise ConflictError(f"Cannot delete a completed order.")

            await uow.orders.delete_order(order)

            await uow.commit()

            
            


    