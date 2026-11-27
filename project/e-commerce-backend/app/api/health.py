from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
async def health_check():
    return {
        "status": "Okay!",
        "application": "E-commerce Backend",
    }