from __future__ import annotations

from decimal import Decimal
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    CheckConstraint,
    Column,
    String,
    DateTime,
    Numeric,
    func,
)

from sqlalchemy.orm import relationship, mapped_column, Mapped
from app.models.base import Base

if TYPE_CHECKING: #avoids unnecessary runtime imports. for circular imports, we can use TYPE_CHECKING to avoid importing the module at runtime, but still have access to the type hints during static analysis.
    from app.models.order import Order

class User(Base):
    __tablename__ = "users"

    user_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    email: Mapped[str] = mapped_column(String(200), nullable=False, unique=True)

    initial_balance: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False, default=Decimal("0.00"), server_default=Decimal("0.00"))
    wallet_balance: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False, default=Decimal("0.00"), server_default=Decimal("0.00"))
    
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    #relationship with order, this returns list of orders placed by the user.
    orders: Mapped[list["Order"]] = relationship( #so that when user returns u_id, we can use user.orders to know which orders are placed by the user, one to many relationship
        "Order", 
        back_populates="user",
        passive_deletes="all", #this tell sqlalchemy, not to issue UPDATE or DELETE statements on related child records when the parent (User) is deleted.
        lazy="raise",
    )

    __table_args__ = (
        CheckConstraint("initial_balance >= 0", name="check_initial_balance_non_negative"),
        CheckConstraint("wallet_balance >=0", name="check_wallet_balance_non_negative"),
    )
