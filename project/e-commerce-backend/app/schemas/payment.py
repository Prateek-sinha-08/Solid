""" Http contracts for payments."""

from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.models.payment import Payment

class PaymentResponse(BaseModel):
    """Response body for payment."""
    model_config = ConfigDict(from_attributes=True)

    payment_id: int
    order_id: int
    amount: Decimal
    created_at: datetime

def payment_to_response(payment: Payment) -> PaymentResponse:
    """Convert Payment model to PaymentResponse schema."""
    return PaymentResponse.model_validate(payment) #this insert values from model(dabba) to response value