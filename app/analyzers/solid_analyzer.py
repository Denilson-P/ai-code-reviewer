import ast
from dataclasses import dataclass


@dataclass(frozen=True)
class SolidIssue:
    principle: str
    rule: str
    message: str
    line: int | None


@dataclass(frozen=True)
class SolidAnalysis:
    issues: list[SolidIssue]

    @property
    def issue_count(self) -> int:
        return len(self.issues)


class PythonSolidAnalyzer:
    def analyze(
        self,
        code: str,
    ) -> SolidAnalysis:
        tree = ast.parse(code)
        issues: list[SolidIssue] = []

        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                issues.extend(
                    self._analyze_class(node),
                )

        return SolidAnalysis(
            issues=issues,
        )

    def _analyze_class(
        self,
        node: ast.ClassDef,
    ) -> list[SolidIssue]:
        issues: list[SolidIssue] = []

        methods = [
            item
            for item in node.body
            if isinstance(item, ast.FunctionDef)
        ]

        if len(methods) > 10:
            issues.append(
                SolidIssue(
                    principle="SRP",
                    rule="too-many-methods",
                    message=(
                        f"A classe '{node.name}' possui mais de "
                        "10 métodos e pode estar acumulando "
                        "responsabilidades demais."
                    ),
                    line=node.lineno,
                ),
            )

        class_length = self._get_class_length(node)

        if class_length > 100:
            issues.append(
                SolidIssue(
                    principle="SRP",
                    rule="large-class",
                    message=(
                        f"A classe '{node.name}' possui mais de "
                        "100 linhas e pode violar o Princípio "
                        "da Responsabilidade Única."
                    ),
                    line=node.lineno,
                ),
            )

        direct_dependencies = self._count_direct_dependencies(node)

        if direct_dependencies > 3:
            issues.append(
                SolidIssue(
                    principle="DIP",
                    rule="too-many-direct-dependencies",
                    message=(
                        f"A classe '{node.name}' cria várias "
                        "dependências concretas diretamente, o que "
                        "pode aumentar o acoplamento."
                    ),
                    line=node.lineno,
                ),
            )

        return issues

    def _count_direct_dependencies(
        self,
        node: ast.ClassDef,
    ) -> int:
        count = 0

        for child in ast.walk(node):
            if not isinstance(child, ast.Call):
                continue

            if isinstance(child.func, ast.Name):
                if child.func.id[:1].isupper():
                    count += 1

        return count

    def _get_class_length(
        self,
        node: ast.ClassDef,
    ) -> int:
        if node.end_lineno is None:
            return 0

        return node.end_lineno - node.lineno + 1