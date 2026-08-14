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

        methods = self._get_methods(node)

        issues.extend(
            self._analyze_srp(
                node=node,
                methods=methods,
            )
        )

        issues.extend(
            self._analyze_ocp(
                methods=methods,
            )
        )

        issues.extend(
            self._analyze_dip(
                node=node,
            )
        )

        return issues

    def _analyze_srp(
        self,
        node: ast.ClassDef,
        methods: list[ast.FunctionDef],
    ) -> list[SolidIssue]:
        issues: list[SolidIssue] = []

        if len(methods) >7:
            issues.append(
                SolidIssue(
                    principle="SRP",
                    rule="too-many-methods",
                    message=(
                        f"A classe '{node.name}' possui mais de "
                        "7 métodos e pode estar acumulando "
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
                        "100 linhas e pode estar concentrando "
                        "responsabilidades demais."
                    ),
                    line=node.lineno,
                ),
            )

        public_methods = [
            method
            for method in methods
            if not method.name.startswith("_")
        ]

        if len(public_methods) > 5:
            issues.append(
                SolidIssue(
                    principle="SRP",
                    rule="too-many-public-methods",
                    message=(
                        f"A classe '{node.name}' expõe muitos métodos "
                        "públicos e pode representar responsabilidades "
                        "demais em uma única abstração."
                    ),
                    line=node.lineno,
                ),
            )

        return issues

    def _analyze_ocp(
        self,
        methods: list[ast.FunctionDef],
    ) -> list[SolidIssue]:
        issues: list[SolidIssue] = []

        for method in methods:
            branch_count = self._count_branching_by_literal(
                method,
            )

            if branch_count >= 3:
                issues.append(
                    SolidIssue(
                        principle="OCP",
                        rule="literal-driven-branching",
                        message=(
                            f"O método '{method.name}' possui várias "
                            "ramificações controladas por valores "
                            "literais e pode exigir modificações "
                            "frequentes para suportar novos casos."
                        ),
                        line=method.lineno,
                    ),
                )

        return issues

    def _analyze_dip(
        self,
        node: ast.ClassDef,
    ) -> list[SolidIssue]:
        issues: list[SolidIssue] = []

        concrete_dependencies = (
            self._count_constructor_dependencies(
                node,
            )
        )

        if concrete_dependencies >= 1:
            issues.append(
                SolidIssue(
                    principle="DIP",
                    rule="concrete-dependency-in-constructor",
                    message=(
                        f"A classe '{node.name}' instancia dependências "
                        "concretas diretamente no construtor. Considere "
                        "receber essas dependências externamente por "
                        "injeção de dependência."
                    ),
                    line=node.lineno,
                ),
            )

        return issues

    def _get_methods(
        self,
        node: ast.ClassDef,
    ) -> list[ast.FunctionDef]:
        return [
            item
            for item in node.body
            if isinstance(item, ast.FunctionDef)
        ]

    def _count_constructor_dependencies(
        self,
        node: ast.ClassDef,
    ) -> int:
        constructor = next(
            (
                item
                for item in node.body
                if isinstance(item, ast.FunctionDef)
                and item.name == "__init__"
            ),
            None,
        )

        if constructor is None:
            return 0

        count = 0

        for child in ast.walk(constructor):
            if not isinstance(child, ast.Assign):
                continue

            if not isinstance(child.value, ast.Call):
                continue

            if not isinstance(child.value.func, ast.Name):
                continue

            if not self._is_self_attribute_assignment(child):
                continue

            if child.value.func.id[:1].isupper():
                count += 1

        return count

    def _is_self_attribute_assignment(
        self,
        node: ast.Assign,
    ) -> bool:
        for target in node.targets:
            if not isinstance(target, ast.Attribute):
                continue

            if (
                isinstance(target.value, ast.Name)
                and target.value.id == "self"
            ):
                return True

        return False

    def _count_branching_by_literal(
        self,
        node: ast.FunctionDef,
    ) -> int:
        count = 0

        for child in ast.walk(node):
            if not isinstance(child, ast.Compare):
                continue

            if any(
                isinstance(comparator, ast.Constant)
                for comparator in child.comparators
            ):
                count += 1

        return count

    def _get_class_length(
        self,
        node: ast.ClassDef,
    ) -> int:
        if node.end_lineno is None:
            return 0

        return node.end_lineno - node.lineno + 1