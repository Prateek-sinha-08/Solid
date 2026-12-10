""" Http contracts for orders."""

from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field
from app.models.order import Order
from app.models.orderitems import OrderItems
from app.services.dto import OrderLineInput

class OrderLineCreateRequest(BaseModel):
    """One cart line(product + quantity) [prices are server-side from catalog]"""
    product_id: int = Field(..., gt=0, description="Product ID")
    quantity: int = Field(..., gt=0, description="Quantity")

class OrderCreateRequest(BaseModel):
    """Request body for creating a new order."""

    items: list[OrderLineCreateRequest] = Field(..., min_length=1, description="List of order items")

class OrderItemsResponse(BaseModel):
    """Response body for order items."""
    model_config = ConfigDict(from_attributes=True)
    order_item_id: int
    product_id: int
    quantity: int
    unit_price: Decimal
    total_price: Decimal

class OrderResponse(BaseModel):
    """Response body for order. Items optional for list endpoints."""

    model_config = ConfigDict(from_attributes=True)
    order_id: int
    user_id: int
    total_price: Decimal
    status: str
    created_at: datetime
    items: list[OrderItemsResponse] | None = Field(default_factory=list) #default_factory means if no value then empty list.


def request_to_order_lines(request: OrderCreateRequest) -> list[OrderLineInput]:
    """Convert OrderCreateRequest to list of OrderLineInput."""
    return [
        OrderLineInput(product_id=item.product_id, quantity=item.quantity)
        for item in request.items
    ]


def order_to_response(
    order: Order,
    items: list[OrderItems] | None = None,
) -> OrderResponse:
    """Convert Order model to OrderResponse schema."""
    base = OrderResponse.model_validate(order)

    if items is not None:
        base.items = [OrderItemsResponse.model_validate(item) for item in items]

    return base