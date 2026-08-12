from dataclasses import dataclass


@dataclass(frozen=True)
class StaticReviewContext:
    quality_score: int
    solid_score: int
    complexity_score: int
    security_score: int
    quality_issues: list[str]
    solid_issues: list[str]
    security_issues: list[str]