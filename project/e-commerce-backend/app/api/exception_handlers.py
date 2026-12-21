"""
Map application exceptions to HTTP status codes.
Services raise ApplicationError subclasses; this module is the only place
that knows about HTTP semantics for those errors.
"""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.schemas.common import ErrorResponse
from app.services.exception import (
    ApplicationError,
    NotFoundError,
    ConflictError,
    InsufficientBalanceError,
    InvalidOperationError,
)

def _status_for(exc: ApplicationError) -> int:
    """Map application errors to HTTP status codes."""
    if isinstance(exc, NotFoundError):
        return 404
    if isinstance(exc, ConflictError):
        return 409
    if isinstance(exc, InsufficientBalanceError):
        return 402 #400
    if isinstance(exc, InvalidOperationError):
        return 400

    return 500

def _code_for(exc: ApplicationError) -> str:
    """Map application errors to machine-readable error codes."""
    return exc.__class__.__name__.removesuffix("Error").upper() #NotFound -> NOT_FOUND

async def application_error_handler(
    request: Request,
    exc: ApplicationError,
) -> JSONResponse:
    """Handle application errors and return HTTP responses as JSON."""
    body = ErrorResponse(
        detail=str(exc),
        error_code=_code_for(exc),
    )

    return JSONResponse(
        status_code=_status_for(exc),
        content=body.model_dump(),
    )


def register_exception_handlers(app: FastAPI) -> None:
    """Register custom exception handlers with the FastAPI application."""
    app.add_exception_handler(ApplicationError, application_error_handler)