import ast
from dataclasses import dataclass


@dataclass(frozen=True)
class QualityIssue:
    rule: str
    message: str
    line: int | None


@dataclass(frozen=True)
class QualityAnalysis:
    issues: list[QualityIssue]

    @property
    def issue_count(self) -> int:
        return len(self.issues)


class PythonQualityAnalyzer:
    def analyze(
        self,
        code: str,
    ) -> QualityAnalysis:
        tree = ast.parse(code)
        issues: list[QualityIssue] = []

        issues.extend(
            self._analyze_functions(tree),
        )

        issues.extend(
            self._analyze_variable_names(tree),
        )

        issues.extend(
            self._analyze_comments(code),
        )

        return QualityAnalysis(
            issues=issues,
        )

    def _analyze_functions(
        self,
        tree: ast.AST,
    ) -> list[QualityIssue]:
        issues: list[QualityIssue] = []

        for node in ast.walk(tree):
            if not isinstance(node, ast.FunctionDef):
                continue

            if self._has_missing_typing(node):
                issues.append(
                    QualityIssue(
                        rule="missing-typing",
                        message=(
                            f"A função '{node.name}' possui "
                            "anotações de tipo ausentes."
                        ),
                        line=node.lineno,
                    ),
                )

            if len(node.args.args) > 5:
                issues.append(
                    QualityIssue(
                        rule="too-many-arguments",
                        message=(
                            f"A função '{node.name}' possui mais "
                            "de cinco parâmetros."
                        ),
                        line=node.lineno,
                    ),
                )

            function_length = self._get_function_length(node)

            if function_length > 30:
                issues.append(
                    QualityIssue(
                        rule="long-function",
                        message=(
                            f"A função '{node.name}' possui mais "
                            "de 30 linhas e pode estar acumulando "
                            "responsabilidades demais."
                        ),
                        line=node.lineno,
                    ),
                )

        return issues

    def _analyze_variable_names(
        self,
        tree: ast.AST,
    ) -> list[QualityIssue]:
        issues: list[QualityIssue] = []

        for node in ast.walk(tree):
            if not isinstance(node, ast.Name):
                continue

            if (
                len(node.id) == 1
                and node.id not in {"i", "j", "x", "y"}
            ):
                issues.append(
                    QualityIssue(
                        rule="short-variable-name",
                        message=(
                            f"A variável '{node.id}' possui um nome "
                            "muito curto e potencialmente pouco claro."
                        ),
                        line=getattr(node, "lineno", None),
                    ),
                )

        return issues

    def _analyze_comments(
        self,
        code: str,
    ) -> list[QualityIssue]:
        issues: list[QualityIssue] = []

        for line_number, line in enumerate(
            code.splitlines(),
            start=1,
        ):
            normalized_line = line.upper()

            if "TODO" in normalized_line:
                issues.append(
                    QualityIssue(
                        rule="todo-comment",
                        message=(
                            "Comentário TODO encontrado no código."
                        ),
                        line=line_number,
                    ),
                )

            if "FIXME" in normalized_line:
                issues.append(
                    QualityIssue(
                        rule="fixme-comment",
                        message=(
                            "Comentário FIXME encontrado no código."
                        ),
                        line=line_number,
                    ),
                )

        return issues

    def _has_missing_typing(
        self,
        node: ast.FunctionDef,
    ) -> bool:
        arguments = [
            argument
            for argument in node.args.args
            if argument.arg not in {"self", "cls"}
        ]

        missing_argument_type = any(
            argument.annotation is None
            for argument in arguments
        )

        missing_return_type = node.returns is None

        return missing_argument_type or missing_return_type

    def _get_function_length(
        self,
        node: ast.FunctionDef,
    ) -> int:
        if node.end_lineno is None:
            return 0

        return node.end_lineno - node.lineno + 1