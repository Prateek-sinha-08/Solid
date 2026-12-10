from typing import Optional, Sequence

from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.product import Product
from app.repo.interface.product_repository import ProductRepositoryInterface

class ProductRepository(ProductRepositoryInterface):
    """
    Concrete SQLAlchemy implementation of ProductRepositoryInterface.

    Responsible only for database persistence and retrieval.

    Business validations and checkout rules belong in the service layer.
    """

    def __init__(self, session: AsyncSession):
        """
        Inject the database session.

        Dependency Injection:
        The repository does not create its own session.
        The Unit of Work provides the session.
        """
        self.session = session

    async def create_product(self, product: Product) -> Product:
        """
        Add a new product to the current database transaction.

        flush() sends SQL to the database and obtains generated
        values such as product_id, without committing the transaction.
        """
        self.session.add(product)

        await self.session.flush() # sends SQL to the database and obtains generated values such as product_id, without committing the transaction.
        return product

    async def get_product_by_id(self, product_id: int) -> Optional[Product]:
        """
        Retrieve a product using its primary key.
        """

        query = select(Product).where(Product.product_id == product_id)

        res = await self.session.execute(query)

        return res.scalar_one_or_none()

    async def get_product_by_id_for_update(self, product_id: int) -> Optional[Product]:
        """
        Retrieve and lock a product for a transaction.
        """
        query = select(Product).where(Product.product_id == product_id).with_for_update() #generates a row-locking query on supported databases, including PostgreSQL.

        res = await self.session.execute(query) #executes the query and returns the result coz the query is not a transaction.

        return res.scalar_one_or_none()

    async def get_all_products(
        self,
        skip: int = 0,
        limit: int = 20,
        is_active: bool = True,
    ) -> Sequence[Product]:
        """
        Retrieve products with pagination.
        """
        # query = select(Product)
        # if is_active:
        #     query = query.where(Product.is_active.is_(True))
        

        # query = query.offset(skip).limit(limit)
        # query = select(Product).where(Product.is_active == is_active).offset(skip).limit(limit)

        # query = (
        #     query
        #     .order_by(Product.product_id.desc())
        #     .offset(skip) # skip the first n records
        #     .limit(limit) # limit the number of records returned
        # )
        query = (
            select(Product)
            .where(Product.is_active.is_(is_active))
            .order_by(Product.product_id.desc())
            .offset(skip)
            .limit(limit)
        )

        res = await self.session.execute(query)

        return res.scalars().all()

    async def update_product(self, product: Product) -> Product:
        """
        Persist changes to an existing product.

        Assumes the supplied product is already loaded
        and attached to this session.
        """
        await self.session.flush()

        return product

    async def deactivate_product(self, product_id: int) -> bool:
        """
        Soft-delete a product by setting is_active=False.
        """

        query = (
            update(Product)
            .where(Product.product_id == product_id)
            .values(is_active=False)
            .execution_options(synchronize_session="fetch")
        )
        res = await self.session.execute(query)

        return res.rowcount > 0

    async def increase_stock(self, product_id: int, quantity: int) -> bool:
        """ Restore stock when a pending order is cancelled or deleted."""
        if quantity <= 0:
            return False

        query = (
            update(Product)
            .where(Product.product_id == product_id)
            .values(quantity=Product.quantity + quantity)
        )
        res = await self.session.execute(query)

        return res.rowcount > 0


    async def decrease_stock(
        self,
        product_id: int,
        quantity: int,
    ) -> bool:
        """
        Atomically decrease stock only if sufficient stock exists
        and the product is active.

        This protects against concurrent purchases overselling stock.

        Note:
        The service must also validate quantity > 0.
        """

        query = (
            update(Product)
            .where(
                Product.product_id == product_id,
                Product.is_active.is_(True),
                Product.stock_quantity >= quantity,
            )
            .values(
                stock_quantity=Product.stock_quantity - quantity
            )
        )

        res = await self.session.execute(query)

        return res.rowcount > 0