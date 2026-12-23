from fastapi import FastAPI

from app.api.router import api_router

app = FastAPI(
    title="Medical Image Analysis API",
    version="0.1.0",
    description="Классификация снимков ОКТ сетчатки по четырём классам",
)

app.include_router(api_router)
