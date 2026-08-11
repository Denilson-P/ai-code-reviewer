import ast
from dataclasses import dataclass

@dataclass(frozen=True)
class ComplexityAnalysis:
    line_count: int
    function_count: int
    class_count: int
    conditional_count: int
    loop_count: int


class PythonComplexityAnalyzer:
    def analyze(
        self,
        code:str,
    ) -> ComplexityAnalysis:
        tree = ast.parse(code)

        return ComplexityAnalysis(
            line_count=len(code.splitlines()),
            function_count=sum(
                isinstance(node, ast.FunctionDef)
                for node in ast.walk(tree)
            ),
            class_count=sum(
                isinstance(node, ast.ClassDef)
                for node in ast.walk(tree)
            ),
            conditional_count=sum(
                isinstance(node, (ast.If, ast.IfExp))
                for node in ast.walk(tree)
            ),
            loop_count=sum(
                isinstance(node, (ast.For, ast.While))
                for node in ast.walk(tree)
            )
        )