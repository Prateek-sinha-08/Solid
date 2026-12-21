from fastapi import APIRouter

from app.api.v1 import orders, payments, products, users, health

api_router = APIRouter(prefix="/v1")

api_router.include_router(orders.router)
api_router.include_router(payments.router)
api_router.include_router(products.router)
api_router.include_router(users.router)
api_router.include_router(health.router)