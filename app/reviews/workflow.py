from app.ai.context import StaticReviewContext
from app.ai.prompt_builder import AIReviewPromptBuilder
from app.ai.protocols import AIReviewProvider
from app.analyzers.complexity_analyzer import PythonComplexityAnalyzer
from app.analyzers.quality_analyzer import PythonQualityAnalyzer
from app.analyzers.security_analyzer import PythonSecurityAnalyzer
from app.analyzers.solid_analyzer import PythonSolidAnalyzer
from app.analyzers.syntax_analyzer import PythonSyntaxAnalyzer
from app.reviews.scoring import ReviewScoring
from app.routes.reviews.dto import (
    CodeReviewResponseDTO,
    ComplexityAnalysisDTO,
    QualityAnalysisDTO,
    QualityIssueDTO,
    SecurityAnalysisDTO,
    SecurityIssueDTO,
    SolidAnalysisDTO,
    SolidIssueDTO,
)


class ReviewCodeWorkflow:
    def __init__(
        self,
        syntax_analyzer: PythonSyntaxAnalyzer,
        complexity_analyzer: PythonComplexityAnalyzer,
        security_analyzer: PythonSecurityAnalyzer,
        quality_analyzer: PythonQualityAnalyzer,
        solid_analyzer: PythonSolidAnalyzer,
        scoring: ReviewScoring,
        prompt_builder: AIReviewPromptBuilder,
        ai_review_provider: AIReviewProvider,
    ) -> None:
        self._syntax_analyzer = syntax_analyzer
        self._complexity_analyzer = complexity_analyzer
        self._security_analyzer = security_analyzer
        self._quality_analyzer = quality_analyzer
        self._solid_analyzer = solid_analyzer
        self._scoring = scoring
        self._prompt_builder = prompt_builder
        self._ai_review_provider = ai_review_provider

    async def execute(
        self,
        code: str,
        language: str,
    ) -> CodeReviewResponseDTO:
        self._syntax_analyzer.validate(code)

        complexity = self._complexity_analyzer.analyze(code)
        security = self._security_analyzer.analyze(code)
        quality = self._quality_analyzer.analyze(code)
        solid = self._solid_analyzer.analyze(code)

        complexity_score = self._scoring.calculate_complexity_score(
            complexity,
        )

        security_score = self._scoring.calculate_security_score(
            security,
        )

        quality_score = self._scoring.calculate_quality_score(
            quality,
        )

        solid_score = self._scoring.calculate_solid_score(
            solid,
        )

        static_context = StaticReviewContext(
            quality_score=quality_score,
            solid_score=solid_score,
            complexity_score=complexity_score,
            security_score=security_score,
            quality_issues=[
                (
                    f"{issue.rule} at line {issue.line}: "
                    f"{issue.message}"
                )
                for issue in quality.issues
            ],
            solid_issues=[
                (
                    f"{issue.principle} - {issue.rule} "
                    f"at line {issue.line}: "
                    f"{issue.message}"
                )
                for issue in solid.issues
            ],
            security_issues=[
                (
                    f"{issue.rule} at line {issue.line}: "
                    f"{issue.message}"
                )
                for issue in security.issues
            ],
        )

        analysis_context = self._prompt_builder.build(
            static_context,
        )

        ai_review = await self._ai_review_provider.generate_review(
            code=code,
            analysis_context=analysis_context,
        )

        return CodeReviewResponseDTO(
            summary=ai_review.summary,
            quality_score=quality_score,
            solid_score=solid_score,
            complexity_score=complexity_score,
            security_score=security_score,
            complexity=ComplexityAnalysisDTO(
                line_count=complexity.line_count,
                function_count=complexity.function_count,
                class_count=complexity.class_count,
                conditional_count=complexity.conditional_count,
                loop_count=complexity.loop_count,
            ),
            security=SecurityAnalysisDTO(
                issue_count=security.issue_count,
                issues=[
                    SecurityIssueDTO(
                        rule=issue.rule,
                        message=issue.message,
                        line=issue.line,
                    )
                    for issue in security.issues
                ],
            ),
            quality=QualityAnalysisDTO(
                issue_count=quality.issue_count,
                issues=[
                    QualityIssueDTO(
                        rule=issue.rule,
                        message=issue.message,
                        line=issue.line,
                    )
                    for issue in quality.issues
                ],
            ),
            solid=SolidAnalysisDTO(
                issue_count=solid.issue_count,
                issues=[
                    SolidIssueDTO(
                        principle=issue.principle,
                        rule=issue.rule,
                        message=issue.message,
                        line=issue.line,
                    )
                    for issue in solid.issues
                ],
            ),
            suggestions=ai_review.suggestions,
        )