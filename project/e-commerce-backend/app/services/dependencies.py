from app.core.database import async_session_factory
from app.services.transaction import TransactionUnitOfWork
from app.services.uow import UnitOfWork


def get_uow() -> UnitOfWork:
    return TransactionUnitOfWork(async_session_factory)