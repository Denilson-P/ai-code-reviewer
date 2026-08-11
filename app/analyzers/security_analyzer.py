import ast
from dataclasses import dataclass


@dataclass(frozen=True)
class SecurityIssue:
    rule: str
    message: str
    line: int | None


@dataclass(frozen=True)
class SecurityAnalysis:
    issues: list[SecurityIssue]

    @property
    def issue_count(self) -> int:
        return len(self.issues)


class PythonSecurityAnalyzer:
    def analyze(
        self,
        code: str,
    ) -> SecurityAnalysis:
        tree = ast.parse(code)
        issues: list[SecurityIssue] = []

        for node in ast.walk(tree):
            issue = self._analyze_node(node)

            if issue is not None:
                issues.append(issue)

        return SecurityAnalysis(
            issues=issues,
        )

    def _analyze_node(
        self,
        node: ast.AST,
    ) -> SecurityIssue | None:
        if isinstance(node, ast.Call):
            return self._analyze_call(node)

        if isinstance(node, ast.ExceptHandler):
            return self._analyze_exception_handler(node)

        return None

    def _analyze_call(
        self,
        node: ast.Call,
    ) -> SecurityIssue | None:
        if isinstance(node.func, ast.Name):
            if node.func.id == "eval":
                return SecurityIssue(
                    rule="dangerous-eval",
                    message="Avoid using eval with untrusted input.",
                    line=node.lineno,
                )

            if node.func.id == "exec":
                return SecurityIssue(
                    rule="dangerous-exec",
                    message="Avoid executing dynamic code with exec.",
                    line=node.lineno,
                )

        if isinstance(node.func, ast.Attribute):
            if (
                node.func.attr == "run"
                and self._has_shell_true(node)
            ):
                return SecurityIssue(
                    rule="subprocess-shell",
                    message=(
                        "Using subprocess with shell=True can expose "
                        "the application to command injection."
                    ),
                    line=node.lineno,
                )

        return None

    def _analyze_exception_handler(
        self,
        node: ast.ExceptHandler,
    ) -> SecurityIssue | None:
        if (
            isinstance(node.type, ast.Name)
            and node.type.id == "Exception"
        ):
            return SecurityIssue(
                rule="broad-exception",
                message=(
                    "Avoid catching Exception directly when a more "
                    "specific exception can be handled."
                ),
                line=node.lineno,
            )

        return None

    def _has_shell_true(
        self,
        node: ast.Call,
    ) -> bool:
        for keyword in node.keywords:
            if (
                keyword.arg == "shell"
                and isinstance(keyword.value, ast.Constant)
                and keyword.value.value is True
            ):
                return True

        return False