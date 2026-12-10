#data transfer objects for the application used to carry data b/w different layers of appl.
from dataclasses import dataclass
from app.models.order import Order
from app.models.orderitems import OrderItems

@dataclass(frozen=True, slots=True)
class OrderLineInput:
    """
    One line on a new order.

    attributes:
    - product_id: catalog product PK.
    - quantity: units to purchase; must be > 0.
    """
    product_id: int
    quantity: int

@dataclass(frozen=True, slots=True)
class OrderDetail:
    """ Order header plus lie items for read APIs."""
    order: Order
    items: list[OrderItems]