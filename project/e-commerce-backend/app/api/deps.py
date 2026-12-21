"""
FastAPI dependency aliases for services.
Keeps router signatures short and documents injected types.
"""

from typing import Annotated
from fastapi import Depends

from app.services.dependencies import (
    get_user_service,
    get_product_service,
    get_order_service,
    get_payment_service,
)

from app.services.user_service import UserService
from app.services.product_service import ProductService
from app.services.order_service import OrderService
from app.services.payment_service import PaymentService

"""
#so annotated is used by fastapi to inject the dependencies into the router
# Annotated[type, metadata1, metadata2, ...]

Reads the metadata, executes the dependency and injects the result 
into the router parameter.

"""

UserServiceDep = Annotated[UserService, Depends(get_user_service)]
ProductServiceDep = Annotated[ProductService, Depends(get_product_service)]
OrderServiceDep = Annotated[OrderService, Depends(get_order_service)]
PaymentServiceDep = Annotated[PaymentService, Depends(get_payment_service)]

