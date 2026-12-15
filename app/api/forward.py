from fastapi import APIRouter, File, UploadFile

router = APIRouter(tags=["forward"])


@router.post("/forward")
async def forward(image: UploadFile = File(..., description="Medical image to analyze")) -> dict:
    return {
        "status": "not_implemented",
        "endpoint": "POST /forward",
        "filename": image.filename,
        "content_type": image.content_type,
    }
