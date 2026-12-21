from collections.abc import AsyncIterator

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    create_async_engine,
    async_sessionmaker,
)
from sqlalchemy import text
from app.models.base import Base

from app.core.config import get_settings
from app.core.logger import get_logger

settings = get_settings()
log = get_logger(__name__) #__name__ is the name of the current module

#create async database engine
engine = create_async_engine(
    settings.DATABASE_URL,
    pool_size=settings.DATABASE_POOL_SIZE,
    max_overflow=settings.DATABASE_MAX_OVERFLOW,
    echo=settings.DEBUG, #log SQL statements if DEBUG is True
    pool_pre_ping=True, #check if connection is alive before using it
)

#create async session factory
async_session_factory = async_sessionmaker(
    bind=engine,
    class_=AsyncSession, #there's a _ dunno why - because class a reserved keyword in python 
    expire_on_commit=False, #prevent automatic expiration of objects after commit
)


async def get_db() -> AsyncIterator[AsyncSession]:
    """
    provide a db session per request and ensure it is closed after use.
    """
    async with async_session_factory() as session: #auto-close the session after use
        try:
            log.info("Database session created")
            yield session

        except Exception as e:
            await session.rollback()
            log.error(f"Database session error: {e}")
            raise
        finally:
            log.info("Database session closed")


async def init_db():
    try:
    #test database connection
        async with engine.begin() as conn:
            await conn.execute(text("SELECT 1"))

            # Dev only: create tables. Replace with Alembic in production.
            await conn.run_sync(Base.metadata.create_all)

        
        log.info("Database connection successful.")
    except Exception as e:
        log.error(f"Database connection failed: {e}")
        raise
    