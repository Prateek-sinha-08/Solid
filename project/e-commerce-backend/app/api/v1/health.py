from fastapi import APIRouter
from app.core.logger import get_logger

log = get_logger(__name__)

router = APIRouter(prefix="/health", tags=["health"])

@router.get("")
async def health_check():
    log.info("Health check endpoint called.")
    return {
        "status": "Okay!",
        "application": "E-commerce Backend",
    }
    log.info("Health check endpoint response sent.")