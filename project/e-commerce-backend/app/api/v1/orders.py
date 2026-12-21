from fastapi import APIRouter, status

from app.api.deps import OrderServiceDep
from app.schemas.common import MessageResponse
from app.schemas.order import (
    OrderCreateRequest, 
    OrderResponse, 
    order_to_response, 
    request_to_order_lines
)

router = APIRouter(prefix="/orders", tags=["orders"])

@router.post(
    "/users/{user_id}/orders",
    response_model=OrderResponse,
    status_code=status.HTTP_201_CREATED,
    summary="create a new order for a user",
)
async def create_order(
    user_id: int,
    body: OrderCreateRequest,
    order_service: OrderServiceDep,
) -> OrderResponse:
    """
    create a new order for a user with a list of items.
    """
    lines = request_to_order_lines(body)
    order = await order_service.create_order(
        user_id=user_id,
        lines=lines,
    )
    # After create, line items exist in DB — load via same UoW pattern in service
    # or return header-only; for Swagger, extend service to return OrderDetail.
    return order_to_response(order, items=order.items)

@router.get("/users/{user_id}", response_model=OrderResponse, summary="get all orders for a user")
async def list_orders(
    user_id: int,
    order_service: OrderServiceDep,
) -> list[OrderResponse]:
    """
    get all orders for a user.
    """
    orders = await order_service.list_orders(user_id)
    return [order_to_response(order) for order in orders]


@router.get("/users/{user_id}/orders/{order_id}", response_model=OrderResponse)
async def get_order(
    user_id: int,
    order_id: int,
    service: OrderServiceDep,
) -> OrderResponse:
    order = await service.get_order(user_id, order_id)
    # Prefer OrderDetail from service + items list
    return order_to_response(order)  # enrich when get_order returns items


@router.delete(
    "/users/{user_id}/orders/{order_id}",
    response_model=MessageResponse,
)
async def delete_order(
    user_id: int,
    order_id: int,
    service: OrderServiceDep,
) -> MessageResponse:
    await service.delete_order(user_id, order_id)
    return MessageResponse(message="Order deleted")