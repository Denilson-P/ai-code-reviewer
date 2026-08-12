from typing import Protocol

from app.ai.models import AIReviewResult


class AIReviewProvider(Protocol):
    async def generate_review(
        self,
        code: str,
        analysis_context: str,
    ) -> AIReviewResult:
        ...