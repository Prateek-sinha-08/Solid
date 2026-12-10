from __future__ import annotations
from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING
from sqlalchemy import (
    DateTime,
    Column,
    ForeignKey,
    CheckConstraint,
    String,
    Numeric,
    func,
)


# represents each individual item in an order.
from sqlalchemy.orm import relationship, mapped_column, Mapped
from app.models.base import Base

if TYPE_CHECKING:
    from app.models.order import Order
    from app.models.product import Product

class OrderItems(Base):
    __tablename__ = "order_items"

    order_item_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.order_id"), nullable=False)

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.product_id", ondelete="RESTRICT"),
        nullable=False,
        index=True, #improves query performance by allowing the database to use an index for faster lookups
    )

    quantity: Mapped[int] = mapped_column(nullable=False)

    unit_price: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)

    total_price: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)

    order: Mapped["Order"] = relationship(
        "Order",
        back_populates="items",
        lazy="raise", #from order.items in order model
    )

    product: Mapped["Product"] = relationship(
        "Product",
        back_populates="order_items"
    )

    __table_args__ = (
    CheckConstraint("quantity > 0", name="check_order_quantity_positive"),
    CheckConstraint("unit_price >= 0", name="check_order_unit_price_non_negative"),
    CheckConstraint("total_price >= 0", name="check_order_total_price_non_negative"),
    # CheckConstraint("status IN ('pending', 'paid', 'cancelled')", name="check_order_status_valid"),
)