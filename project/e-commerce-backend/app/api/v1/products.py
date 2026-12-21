from fastapi import APIRouter, status, Query

from app.api.deps import ProductServiceDep
from app.schemas.product import (
    ProductCreateRequest,
    ProductResponse,
    product_to_response,
)

router = APIRouter(prefix="/products", tags=["products"])

@router.post(
    "",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED,
    summary="create a new product",
)
async def create_product(
    body: ProductCreateRequest,
    product_service: ProductServiceDep,
) -> ProductResponse:
    """
    create a new product with a name, description, and price.
    Args:
        - body: validated product payload.
        - service: injected product use-case service.
    """
    product = await product_service.create_product(
        product_name=body.product_name,
        price=body.price,
        quantity=body.quantity,
    )
    return product_to_response(product)

@router.get(
    "",
    response_model=list[ProductResponse],
    summary="get all products",
)
async def list_products(
    product_service: ProductServiceDep,
    skip: int = Query(0, ge=0, description="number of items to skip"),
    limit: int = Query(10, ge=1, le=100, description="number of items to return"),
    is_active: bool = Query(True, description="filter by active status"),
) -> list[ProductResponse]:
    """
    get all products with optional filtering.
    Args:
        - service: injected product use-case service.
        - skip: number of items to skip.
        - limit: number of items to return.
        - is_active: filter by active status.
    """
    products = await product_service.get_all_products(
        skip=skip,
        limit=limit,
        is_active=is_active,
    )
    return [product_to_response(product) for product in products]


@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(product_id: int, service: ProductServiceDep) -> ProductResponse:
    product = await service.get_product_by_id(product_id)
    return product_to_response(product)


@router.post("/{product_id}/deactivate", response_model=ProductResponse)
async def deactivate_product(
    product_id: int,
    service: ProductServiceDep,
) -> ProductResponse:
    """Soft-delete from storefront (is_active=False)."""
    await service.deactivate_product(product_id)
    product = await service.get_product_by_id(product_id)
    return product_to_response(product)