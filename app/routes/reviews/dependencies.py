from app.analyzers.complexity_analyzer import PythonComplexityAnalyzer
from app.analyzers.quality_analyzer import PythonQualityAnalyzer
from app.analyzers.security_analyzer import PythonSecurityAnalyzer
from app.analyzers.solid_analyzer import PythonSolidAnalyzer
from app.analyzers.syntax_analyzer import PythonSyntaxAnalyzer
from app.reviews.scoring import ReviewScoring
from app.reviews.service import ReviewService
from app.reviews.workflow import ReviewCodeWorkflow
from app.routes.reviews.controller import ReviewController


def get_review_controller() -> ReviewController:
    syntax_analyzer = PythonSyntaxAnalyzer()
    complexity_analyzer = PythonComplexityAnalyzer()
    security_analyzer = PythonSecurityAnalyzer()
    quality_analyzer = PythonQualityAnalyzer()
    solid_analyzer = PythonSolidAnalyzer()
    scoring = ReviewScoring()

    workflow = ReviewCodeWorkflow(
        syntax_analyzer=syntax_analyzer,
        complexity_analyzer=complexity_analyzer,
        security_analyzer=security_analyzer,
        quality_analyzer=quality_analyzer,
        solid_analyzer=solid_analyzer,
        scoring=scoring,
    )

    service = ReviewService(
        workflow=workflow,
    )

    return ReviewController(
        service=service,
    )