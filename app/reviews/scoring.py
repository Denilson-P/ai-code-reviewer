from app.analyzers.complexity_analyzer import ComplexityAnalysis
from app.analyzers.quality_analyzer import QualityAnalysis
from app.analyzers.security_analyzer import SecurityAnalysis
from app.analyzers.solid_analyzer import SolidAnalysis


class ReviewScoring:
    def calculate_complexity_score(
        self,
        analysis: ComplexityAnalysis,
    ) -> int:
        score = 100

        score -= analysis.conditional_count * 5
        score -= analysis.loop_count * 5

        if analysis.function_count > 5:
            score -= 10

        if analysis.class_count > 3:
            score -= 10

        if analysis.line_count > 100:
            score -= 15

        return max(score, 0)

    def calculate_security_score(
        self,
        analysis: SecurityAnalysis,
    ) -> int:
        score = 100

        for issue in analysis.issues:
            if issue.rule in {
                "dangerous-eval",
                "dangerous-exec",
                "subprocess-shell",
            }:
                score -= 25

            elif issue.rule == "broad-exception":
                score -= 10

        return max(score, 0)

    def calculate_quality_score(
        self,
        analysis: QualityAnalysis,
    ) -> int:
        score = 100

        for issue in analysis.issues:
            if issue.rule == "missing-typing":
                score -= 10

            elif issue.rule == "too-many-arguments":
                score -= 10

            elif issue.rule == "long-function":
                score -= 15

            elif issue.rule == "short-variable-name":
                score -= 5

            elif issue.rule in {
                "todo-comment",
                "fixme-comment",
            }:
                score -= 5

        return max(score, 0)

    def calculate_solid_score(
        self,
        analysis: SolidAnalysis,
    ) -> int:
        score = 100

        penalties = {
            "too-many-methods": 10,
            "large-class": 10,
            "too-many-public-methods": 15,
            "literal-driven-branching": 15,
            "concrete-dependencies-in-constructor": 20,
        }

        for issue in analysis.issues:
            score -= penalties.get(
                issue.rule,
                0,
            )

        return max(score, 0)