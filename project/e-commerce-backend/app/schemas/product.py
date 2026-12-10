""" Http contracts for products."""

from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field
from app.models.product import Product

class ProductCreateRequest(BaseModel):
    """Request body for creating a new product."""
    product_name: str = Field(..., min_length=1, max_length=200)
    price: Decimal = Field(..., gt=0, decimal_places=2)
    quantity: int = Field(..., ge=0, description="Initial stock quantity")

class ProductResponse(BaseModel):
    """Public product representation."""

    model_config = ConfigDict(from_attributes=True)
    product_id: int
    product_name: str
    price: Decimal
    quantity: int
    is_active: bool
    created_at: datetime

def product_to_response(product: Product) -> ProductResponse:
    """Convert Product model to ProductResponse schema."""
    return ProductResponse.model_validate(product)