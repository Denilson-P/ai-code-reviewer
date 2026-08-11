from app.reviews.service import ReviewService
from app.routes.reviews.dto import (
    CodeReviewRequestDTO,
    CodeReviewResponseDTO,
)


class ReviewController:
    def __init__(
        self,
        service: ReviewService,
    ) -> None:
        self._service = service

    async def review(
        self,
        request: CodeReviewRequestDTO,
    ) -> CodeReviewResponseDTO:
        return await self._service.review(
            code=request.code,
            language=request.language,
        )