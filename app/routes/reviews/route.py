from fastapi import APIRouter, Depends

from app.routes.reviews.controller import ReviewController
from app.routes.reviews.dependencies import get_review_controller
from app.routes.reviews.dto import (
    CodeReviewRequestDTO,
    CodeReviewResponseDTO,
)

router = APIRouter(
    prefix="/reviews",
    tags=["Reviews"],
)


@router.post(
    "",
    response_model=CodeReviewResponseDTO,
)
async def review_code(
    request: CodeReviewRequestDTO,
    controller: ReviewController = Depends(
        get_review_controller,
    ),
) -> CodeReviewResponseDTO:
    return await controller.review(request)