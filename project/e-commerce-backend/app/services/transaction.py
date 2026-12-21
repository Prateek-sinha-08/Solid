from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
)

from app.repo.interface import (
    UserRepositoryInterface,
    OrderRepositoryInterface,
    PaymentRepositoryInterface,
    OrderItemsRepositoryInterface,
    ProductRepositoryInterface,
)

from app.repo.implementation import (
    UserRepository,
    OrderRepository,
    PaymentRepository,
    OrderItemsRepository,
    ProductRepository,
)

from app.services.uow import UnitOfWork

class TransactionUnitOfWork(UnitOfWork):
    def __init__(
        self,
        session_factory: async_sessionmaker[AsyncSession],
    ):
    
        self.session_factory = session_factory
        self.session: AsyncSession | None = None

        self._users: UserRepositoryInterface | None = None
        self._orders: OrderRepositoryInterface | None = None
        self._payments: PaymentRepositoryInterface | None = None
        self._order_items: OrderItemsRepositoryInterface | None = None
        self._products: ProductRepositoryInterface | None = None


    @property
    def users(self) -> UserRepositoryInterface:
        assert self._users is not None
        return self._users

    @property
    def orders(self) -> OrderRepositoryInterface:
        assert self._orders is not None
        return self._orders

    @property
    def payments(self) -> PaymentRepositoryInterface:
        assert self._payments is not None
        return self._payments

    @property
    def order_items(self) -> OrderItemsRepositoryInterface:
        assert self._order_items is not None
        return self._order_items

    @property
    def products(self) -> ProductRepositoryInterface:
        assert self._products is not None
        return self._products

    async def __aenter__(self):
        self.session = self.session_factory() #create a new session

        await self.session.begin() #start a new transaction

        # all repo share the same session.
        self._users = UserRepository(self.session)
        self._orders = OrderRepository(self.session)
        self._payments = PaymentRepository(self.session)
        self._products = ProductRepository(self.session)
        self._order_items = OrderItemsRepository(self.session)

        return self

    async def __aexit__(self, exc_type, exc_value, traceback) -> None:
        try:
            if self.session is not None:
                #rollback the transaction if it's not committed.
                if self.session.in_transaction(): #if commit 200, there's no transaction. if no commit, there's a transaction. so rollback.
                    await self.session.rollback()
            
        finally:
            if self.session is not None:
                await self.session.close()

            #clear ref after transaction ends.
            self.session = None
            self._users = None
            self._orders = None
            self._payments = None
            self._products = None
            self._order_items = None
    
    async def commit(self) -> None:
        if self.session is None:
            raise RuntimeError("Session is not open")
        await self.session.commit()

