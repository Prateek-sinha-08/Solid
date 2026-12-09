from decimal import Decimal
from typing import Callable

from app.models.order import Order
from app.models.orderitems import OrderItem
from app.services.dto import OrderLineInput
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

    
    @staticmethod
    def _normalize_lines(lines: list[OrderLineInput]) -> list[OrderLineInput]:
        """
        Validate quantities and merge duplicate product_ids.
        Raises InvalidOperationError when quantity <= 0.
        """
        merged: dict[int, int] = {}
        for line in lines:
            if line.quantity <= 0:
                raise InvalidOperationError("Quantity must be greater than zero")
            merged[line.product_id] = merged.get(line.product_id, 0) + line.quantity
        return sorted(
            [OrderLineInput(product_id=pid, quantity=qty) for pid, qty in merged.items()],
            key=lambda x: x.product_id,
        )

    async def create_order(
        self,
        user_id: int,
        lines: list[OrderLineInput],
    ) -> Order:
        """
        Place a pending order from a catalog lines.

        Args:
        user_id: int,
        lines: At least one (product_id, quantity) pair.

        Returns:
        Order: The created order.
        """
        if not lines:
            raise InvalidOperationError("Order must contains at least item.")

        normalized = self._normalize_lines(lines)

        async with self.uow_factory() as uow:
            if await uow.users.get_user_by_id(user_id) is None:
                raise NotFoundError(f"User not found.")

            order_items = list[OrderItem] = []
            total_price = Decimal("0.00")

            for line in normalized:
                product = await uow.products.get_product_by_id_for_update(
                    line.product_id
                )

                if product is None:
                    raise NotFoundError(f"Product not found.")

                if not product.is_active:
                    raise ConflictError(
                        f"Product {line.product_id} is not active."
                    )

                if product.stock_quantity < line.quantity:
                    raise ConflictError(
                        f"Insufficient stock for product {line.product_id}."
                    )

                unit_price = product.price
                line_total = unit_price * line.quantity
                total_price += line_total

                order_items.append(
                    OrderItem(
                    product_id=line.product_id,
                    quantity=line.quantity,
                    unit_price=unit_price,
                    total_price=line_total,
                    )
                )

            order = Order(
                user_id=user_id,
                total_price=total_price,
                status="pending",
                items=order_items,
            )

            await uow.orders.create_order(order)

            for line in normalized:
                decreased = await uow.products.decrease_stock(
                    line.product_id,
                    line.quantity,
                )
                if not decreased:
                    raise ConflictError(
                        f"Failed to decrease stock for product {line.product_id}."
                    )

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
        """
        List all orders for a user.

        Args:
        user_id: int,

        Returns:
        list[Order]: The list of orders.
        """
        async with self.uow_factory() as uow:

            user = await uow.users.get_user_by_id(user_id)

            if user is None:
                raise NotFoundError(f"User not found.")

            orders = await uow.orders.list_orders_by_user_id(user_id)

            return orders


    async def delete_order(
        self, 
        user_id: int, 
        order_id: int
        ) -> None:
        """
        Delete a pending order and restore reserved stock.
        Paid or cancelled orders cannot be deleted.
        """
        async with self._uow_factory() as uow:
            order = await uow.orders.get_order_by_id_for_update(order_id)

            if order is None or order.user_id != user_id:
                raise NotFoundError("Order not found")
            
            if order.status != "pending":
                raise ConflictError("Cannot delete a non-pending order")
            
            items = await uow.order_items.list_by_order_id(order_id)
            
            for item in items:
                await uow.products.increase_stock(item.product_id, item.quantity)
            
            await uow.orders.delete_order(order)
            await uow.commit()

            
            


    