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

from sqlalchemy.orm import relationship, mapped_column, Mapped
from app.models.base import Base

"""
#avoids unnecessary runtime imports. for circular imports, we can use TYPE_CHECKING to avoid 
importing the module at runtime, but still have access to the type hints during static analysis.
"""
if TYPE_CHECKING: 
    from app.models.user import User
    from app.models.payment import Payment
    from app.models.orderitems import OrderItems

#represents the entire order placed by a user.
class Order(Base):
    __tablename__ = "orders"

    order_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.user_id", ondelete="RESTRICT"), #cannot delete user with orders
        nullable=False,
        index=True, #improves query performance by allowing the database to use an index for faster lookups
    )

    # product_name: Mapped[str] = mapped_column(String(200), nullable=False)

    # quantity: Mapped[int] = mapped_column(nullable=False)
    # unit_price: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    
    total_price: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False) #total price of all items in the order + any extra fees if

    status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="pending",
        server_default="pending",
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )


    #relationship with user
    user: Mapped["User"] = relationship( #so that when order returns o_id, we can use order.user to know which user placed the order, one to many relationship
        "User", 
        back_populates="orders",
        lazy="raise",
    )

    items: Mapped[list["OrderItems"]] = relationship(
        "OrderItems", #target model (class name)
        back_populates="order", #from orderitems.order in orderitems model (column name)
        cascade="all, delete-orphan",
        lazy="raise",
    )

    payment: Mapped["Payment" | "None"] = relationship( #to access other table from this table, one to one relationship
        "Payment",
        back_populates="order",
        uselist=False, #false because one order can have only one payment, and one payment can belong to only one order
        passive_deletes="all",
        lazy="raise",
    )


    __table_args__ = (
        # CheckConstraint("quantity > 0", name="check_order_quantity_positive"),
        # CheckConstraint("unit_price >= 0", name="check_order_unit_price_non_negative"),
        # CheckConstraint("total_price >= 0", name="check_order_total_price_non_negative"),
        CheckConstraint("total_price >=0", name="check_order_total_price_non_negative"),
        CheckConstraint("status IN ('pending', 'paid', 'cancelled')", name="check_order_status_valid"),
    )
