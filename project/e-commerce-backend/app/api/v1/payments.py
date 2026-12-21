"""Payment HTTP endpoints."""

from fastapi import APIRouter, status

from app.api.deps import PaymentServiceDep
from app.schemas.payment import PaymentResponse, payment_to_response

router = APIRouter(tags=["payments"])


@router.post(
    "/users/{user_id}/orders/{order_id}/pay",
    response_model=PaymentResponse,
    status_code=status.HTTP_201_CREATED,
)
async def pay_order(
    user_id: int,
    order_id: int,
    service: PaymentServiceDep,
) -> PaymentResponse:
    """Pay a pending order from the user's wallet."""
    payment = await service.pay_order(user_id=user_id, order_id=order_id)
    return payment_to_response(payment)


@router.get(
    "/users/{user_id}/payments",
    response_model=list[PaymentResponse],
)
async def payment_history(
    user_id: int,
    service: PaymentServiceDep,
) -> list[PaymentResponse]:
    payments = await service.get_payment_history(user_id)
    return [payment_to_response(p) for p in payments]