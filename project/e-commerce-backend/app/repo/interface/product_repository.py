from abc import ABC, abstractmethod
from typing import Optional, Sequence

from app.models.product import Product

class ProductRepositoryInterface(ABC):
    """
    Abstract contract for Product database operations.

    The service layer will depend on this interface rather
    than depending directly on SQLAlchemy implementation.

    Any concrete Product repository must implement all
    abstract methods defined here.
    """
    @abstractmethod
    async def create_product(self, product: Product) -> Product:
        """
        Create a new product.

        Args:
            product: Product SQLAlchemy model instance.

        Returns:
            The created product.
        """
        raise NotImplementedError


    @abstractmethod
    async def get_product_by_id_for_update(
        self,
        product_id: int,
    ) -> Optional[Product]:
        """
        Retrieve and lock a product for a transaction.
        """
        raise NotImplementedError

    @abstractmethod
    async def get_product_by_id(self, product_id: int) -> Optional[Product]:
        """
        Retrieve a product using its primary key.

        Returns:
            Product if found, otherwise None.
        """
        raise NotImplementedError

    @abstractmethod
    async def get_all_products(
        self,
        skip: int = 0,
        limit: int = 20,
        is_active: bool = True,
    ) -> Sequence[Product]:
        """
        Retrieve products with pagination.

        Args:
            skip: Number of records to skip.
            limit: Maximum records to return.
            is_active: If True, return active products only.
        """
        raise NotImplementedError

    @abstractmethod
    async def update_product(self, product: Product) -> Product:
        """
        Persist changes made to an existing product.

        Args:
            product: Existing product instance with modifications.

        Returns:
            Updated product.
        """
        raise NotImplementedError

    @abstractmethod
    async def deactivate_product(self, product_id: int) -> bool:
        """
        Deactivate a product without deleting it.

        Returns:
            True if a product was found and deactivated,
            otherwise False.
        """
        raise NotImplementedError

    @abstractmethod
    async def increase_stock(
        self,
        product_id: int,
        quantity: int,
    ) -> bool:
        """
        Atomically increase product stock.
        """
        raise NotImplementedError

    @abstractmethod
    async def decrease_stock(
        self,
        product_id: int,
        quantity: int,
    ) -> bool:
        """
        Atomically decrease product stock.

        Args:
            product_id: Primary key of the product.
            quantity: Amount to decrease.

        Returns:
            True if stock was successfully decreased,
            otherwise False.
        """
        raise NotImplementedError

    