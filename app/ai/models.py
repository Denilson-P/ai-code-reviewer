from pydantic import BaseModel, Field


class AIReviewResult(BaseModel):
    summary: str = Field(
        min_length=1,
        max_length=1_500,
    )
    suggestions: list[str] = Field(
        min_length=1,
        max_length=5,
    )