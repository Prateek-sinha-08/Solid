
from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import (
    DateTime,
    CheckConstraint,
    String,
    Text,
    Numeric,
    Boolean,
    Integer,
    func,
)

from sqlalchemy.orm import relationship, mapped_column, Mapped

from app.models.base import Base


"""
Avoids unnecessary runtime imports.

TYPE_CHECKING allows us to use type hints without
introducing circular imports at runtime.
"""

if TYPE_CHECKING:
    from app.models.order_item import OrderItem


class Product(Base):
    __tablename__ = "products"

    product_id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    product_name: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
        index=True,
    )

    # description: Mapped[str | None] = mapped_column(
    #     Text,
    #     nullable=True,
    # )

    price: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False,
    )

    quantity: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
        server_default="0",
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
        server_default="true",
    ) #to check if the product is still available for sale or not by default it is true and remove it for user

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    # Relationship with OrderItem
    # One product can appear in multiple order items.
    order_items: Mapped[list["OrderItem"]] = relationship( #one to many r/w bcoz this product can be in multiple orders
        "OrderItem",
        back_populates="product",
        lazy="raise",
    )

    __table_args__ = (
        CheckConstraint(
            "price >= 0",
            name="check_product_price_non_negative",
        ),

        CheckConstraint(
            "stock_quantity >= 0",
            name="check_product_stock_non_negative",
        ),
    )
