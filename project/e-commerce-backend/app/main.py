from fastapi import FastAPI

from app.api.health import router as health_router

app = FastAPI(
    title="SOLID E-commerce Backend",
    description="A backend application for an e-commerce platform following SOLID principles.",
    version="1.0.0",
)

app.include_router(health_router, prefix="/api") #writes /api/health