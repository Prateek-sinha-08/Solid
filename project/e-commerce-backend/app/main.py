#fastapi imports
from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi import Depends

#core imports
from app.core.config import get_settings, Settings
from app.core.database import init_db, engine
from app.core.logger import configure_logging, get_logger


#api imports
from app.api.exception_handlers import register_exception_handlers
from app.api.v1.router import api_router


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
        await init_db()
        yield
    
    finally:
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


register_exception_handlers(app)
app.include_router(api_router) #writes /api/v1