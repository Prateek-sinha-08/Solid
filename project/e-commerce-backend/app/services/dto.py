#data transfer objects for the application used to carry data b/w different layers of appl.
from dataclasses import dataclass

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