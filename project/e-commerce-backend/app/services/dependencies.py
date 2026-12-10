from app.core.database import async_session_factory
from app.services.transaction import TransactionUnitOfWork
from app.services.uow import UnitOfWork
from app.services.user_service import UserService
from app.services.product_service import ProductService
from app.services.order_service import OrderService
from app.services.payment_service import PaymentService

def get_uow() -> UnitOfWork:
    return TransactionUnitOfWork(async_session_factory)

# app/services/dependencies.py (example factories)
def get_user_service() -> UserService:
    return UserService(get_uow)

def get_product_service() -> ProductService:
    return ProductService(get_uow)

def get_order_service() -> OrderService:
    return OrderService(get_uow)

def get_payment_service() -> PaymentService:
    return PaymentService(get_uow)