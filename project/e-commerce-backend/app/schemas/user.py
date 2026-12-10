""" http contracts for users."""

from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, EmailStr, Field
from app.models.user import User

class UserCreateRequest(BaseModel):
    """Request body for creating a new user."""
    name: str = Field(..., min_length=1, max_length=200)
    email: EmailStr = Field(..., format="email")
    initial_balance: Decimal = Field(..., gt=0, decimal_places=2)

class UserResponse(BaseModel):
    """Public user representation (no password = none in model yet)."""

    model_config = ConfigDict(from_attributes=True) #This is a pydantic config option that allows us to convert a SQLAlchemy model to a pydantic model.
    user_id: int
    name: str
    email: EmailStr
    initial_balance: Decimal
    wallet_balance: Decimal
    created_at: datetime

def user_to_response(user: User) -> UserResponse:
    """Convert User model to UserResponse schema."""
    return UserResponse.model_validate(user)