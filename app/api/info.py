from fastapi import APIRouter

router = APIRouter(tags=["info"])


@router.get("/info")
def get_info() -> dict:
    return {
        "name": "Medical Image Analysis API",
        "version": "0.1.0",
        "description": "FastAPI service for medical image analysis",
    }
