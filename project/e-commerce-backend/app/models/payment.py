from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    Numeric,
    func,
)
from sqlalchemy.orm import relationship, mapped_column, Mapped

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.order import Order

class Payment(Base):
    __tablename__ = "payments"

    payment_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.order_id", ondelete="RESTRICT"), #cannot delete order with payments
        nullable=False,
    )

    amount: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    #each payment belongs to one order, and each order can have multiple payments. This is a one-to-many relationship.
    order: Mapped["Order"] = relationship(
        "Order",
        back_populates="payments",
        lazy="raise",
    )

    __table_args__ = (
        UniqueConstraint("order_id", name="uq_payment_order_id_positive"),
        CheckConstraint("amount", "created_at", name="ck_payment_amount_positive"),
    )