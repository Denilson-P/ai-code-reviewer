from fastapi import APIRouter

from app.routes.health.route import router as health_router
from app.routes.reviews.route import router as reviews_router


api_router = APIRouter(
    prefix="/api/v1",
)

api_router.include_router(health_router)
api_router.include_router(reviews_router)