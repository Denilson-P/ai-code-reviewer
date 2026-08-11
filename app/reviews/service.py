from app.reviews.workflow import ReviewCodeWorkflow
from app.routes.reviews.dto import CodeReviewResponseDTO


class ReviewService:
    def __init__(
        self,
        workflow: ReviewCodeWorkflow,
    ) -> None:
        self._workflow = workflow

    async def review(
        self,
        code: str,
        language: str,
    ) -> CodeReviewResponseDTO:
        return await self._workflow.execute(
            code=code,
            language=language,
        )