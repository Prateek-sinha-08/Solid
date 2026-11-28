#fastapi imports
from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi import Depends

#sqlalchemy imports
from sqlalchemy import text

#api imports
from app.api.health import router as health_router

#core imports
from app.core.config import get_settings, Settings
from app.core.database import engine
from app.core.logger import configure_logging, get_logger


settings = get_settings()
log = get_logger(__name__) #__name__ is the name of the current module


@asynccontextmanager
async def lifespan(app: FastAPI):
    """This function is called when the application starts and stops.
    It is used to perform startup and shutdown tasks, such as database connection setup and teardown.
    """
    #startup tasks
    configure_logging()  # Ensure logging is configured
    log.info("Starting up the application...")
    try:
        #test database connection
        async with engine.connect() as conn:
            await conn.execute(text("SELECT 1"))
            
        log.info("Database connection successful.")
        yield
    except Exception as e:
        log.error(f"Database connection failed: {e}")
        raise

    finally:
        #shutdown tasks
        log.info("Shutting down the application...")
        await engine.dispose()
        log.info("Database connection closed.")

app = FastAPI(
    title=settings.APP_NAME,
    description="A backend application for an e-commerce platform following SOLID principles.",
    version="1.0.0",
    lifespan=lifespan,
)

@app.get("/")
async def home(settings: Settings = Depends(get_settings)):
    return {"app_name": settings.APP_NAME}


app.include_router(health_router, prefix="/api") #writes /api/health