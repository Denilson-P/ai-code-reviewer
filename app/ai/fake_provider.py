from app.ai.models import AIReviewResult


class FakeAIReviewProvider:
    async def generate_review(
        self,
        code: str,
        analysis_context: str,
    ) -> AIReviewResult:
        return AIReviewResult(
            summary=(
                "AI review generated successfully from "
                "the static analysis context."
            ),
            suggestions=[
                "Review the issues identified by static analysis.",
                "Prioritize security and maintainability improvements.",
            ],
        )