from fastapi import APIRouter

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login")
def login() -> dict:
    return {"status": "not_implemented", "endpoint": "POST /auth/login"}


@router.post("/register")
def register() -> dict:
    return {"status": "not_implemented", "endpoint": "POST /auth/register"}
