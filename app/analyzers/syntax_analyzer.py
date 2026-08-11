import ast

from app.reviews.exceptions import InvalidPythonSyntaxException


class PythonSyntaxAnalyzer:
    def validate(
        self,
        code: str,
    ) -> None:
        try:
            ast.parse(code)
        except SyntaxError as exception:
            raise InvalidPythonSyntaxException(
                "The provided Python code contains invalid syntax.",
            ) from exception