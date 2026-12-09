"""Product catalog use cases."""

from decimal import Decimal
from typing import Callable, Sequence

from app.models.product import Product
from app.services.uow import UnitOfWork
from app.services.exception import InvalidOperationError, NotFoundError, ConflictError

class ProductService:
    """
    Manages product catalog operations.
    stock changes during checkout belong in OrderService to keep 
    checkout rules in one place (avoids splitting atomic checkout).
    """

    def __init__(
        self,
        uow_factory: Callable[[], UnitOfWork],
     ) -> None:
        self.uow_factory = uow_factory

    async def create_product(
        self,
        product_name: str,
        price: Decimal,
        quantity: int,
    ) -> Product:
        """
        Create a new product.
        """
        if not product_name.strip():
            raise InvalidOperationError("Product name cannot be empty")

        if not price.is_finite() or price < 0 :
            raise InvalidOperationError("Price must be a positive finite number")

        if quantity < 0:
            raise InvalidOperationError("Quantity must be a positive number")

        async with self.uow_factory() as uow:
            product = Product(
                product_name=product_name.strip(),
                price=price,
                quantity=quantity,
                is_active=True,
            )

            created = await uow.products.create_product(product)

            await uow.commit()

            return created

    async def get_product_by_id(
        self,
        product_id: int,
    ) -> Product:
        async with self.uow_factory() as uow:
            product = await uow.products.get_product_by_id(product_id)

            if product is None:
                raise NotFoundError("Product not found")

            return product

    async def get_product_by_id_for_update(
        self,
        product_id: int,
    ) -> Product:
        async with self.uow_factory() as uow:
            product = await uow.products.get_product_by_id_for_update(product_id)

            if product is None:
                raise NotFoundError("Product not found")

            return product

    async def get_all_products(
        self,
        skip: int = 0,
        limit: int = 20,
        is_active: bool = True,
    ) -> Sequence[Product]:
        """
        List products with pagination and optional active filter.
        """

        if skip < 0 or limit <=0:
            raise InvalidOperationError("Invalid pagination parameters")

        async with self.uow_factory() as uow:
            products = await uow.products.get_all_products(skip, limit, is_active)

            return products

    async def update_product(
        self,
        product: Product,
    ) -> Product:
        """
        Update an existing product.
        """
        if not product.product_name.strip():
            raise InvalidOperationError("Product name cannot be empty")

        if not product.price.is_finite() or product.price < 0:
            raise InvalidOperationError("Price must be a positive finite number")

        if product.quantity < 0:
            raise InvalidOperationError("Quantity must be a positive number")
            
        async with self.uow_factory() as uow:
            updated = await uow.products.update_product(product)

            await uow.commit()

            return updated

    async def deactivate_product(
        self,
        product_id: int,
    ) -> bool:
        """
        Deactivate a product.
        """
        async with self.uow_factory() as uow:
            deactivated = await uow.products.deactivate_product(product_id)

            await uow.commit()

            return deactivated

    async def increase_stock(
        self,
        product_id: int,
        quantity: int,
    ) -> bool:
        """
        Increase stock of a product.
        """
        if quantity <= 0:
            # raise InvalidOperationError("Quantity must be a positive number")
            return False

        async with self.uow_factory() as uow:
            increased = await uow.products.increase_stock(product_id, quantity)

            await uow.commit()

            return increased

    async def decrease_stock(
        self,
        product_id: int,
        quantity: int,
    ) -> bool:
        """
        Decrease stock of a product.
        """
        if quantity <= 0:
            return False

        async with self.uow_factory() as uow:
            decreased = await uow.products.decrease_stock(product_id, quantity)

            await uow.commit()

            return decreased
        
        