from pydantic import BaseModel, Field


class CodeReviewRequestDTO(BaseModel):
    code: str = Field(
        min_length=1,
        max_length=20_000,
    )
    language: str = "python"


class ComplexityAnalysisDTO(BaseModel):
    line_count: int
    function_count: int
    class_count: int
    conditional_count: int
    loop_count: int


class SecurityIssueDTO(BaseModel):
    rule: str
    message: str
    line: int | None


class SecurityAnalysisDTO(BaseModel):
    issue_count: int
    issues: list[SecurityIssueDTO]


class QualityIssueDTO(BaseModel):
    rule: str
    message: str
    line: int | None


class QualityAnalysisDTO(BaseModel):
    issue_count: int
    issues: list[QualityIssueDTO]


class SolidIssueDTO(BaseModel):
    principle: str
    rule: str
    message: str
    line: int | None


class SolidAnalysisDTO(BaseModel):
    issue_count: int
    issues: list[SolidIssueDTO]


class CodeReviewResponseDTO(BaseModel):
    summary: str
    quality_score: int
    solid_score: int
    complexity_score: int
    security_score: int
    complexity: ComplexityAnalysisDTO
    security: SecurityAnalysisDTO
    quality: QualityAnalysisDTO
    solid: SolidAnalysisDTO 
    suggestions: list[str]