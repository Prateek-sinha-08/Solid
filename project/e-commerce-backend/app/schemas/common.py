"""Shared API response helpers"""

from pydantic import BaseModel, Field

class ErrorResponse(BaseModel):
    """
    Shared error body returned by global exceptio handlers.

    Attributes:
    - detail: human-readable error message safe to show clients.
    - error_code: stable machine-readable code.
    """
    detail: str = Field(..., examples=["User not found"]) #... means required
    error_code: str = Field(..., examples=["NOT_FOUND"])

class MessageResponse(BaseModel):
    """ Simple success message (eg; after DELETE)."""
    message: str = Field(..., examples=["Order deleted"])

