from openai import AsyncOpenAI

from app.ai.models import AIReviewResult


class OpenAIReviewProvider:
    def __init__(
        self,
        client: AsyncOpenAI,
        model: str,
    ) -> None:
        self._client = client
        self._model = model

    async def generate_review(
        self,
        code: str,
        analysis_context: str,
    ) -> AIReviewResult:
        response = await self._client.responses.parse(
            model=self._model,
            input=[
                {
                    "role": "system",
                    "content": (
                        "Você é um engenheiro de software sênior "
                        "especializado em revisão de código Python. "
                        "Responda sempre em português do Brasil."
                    ),
                },
                {
                    "role": "user",
                    "content": (
                        f"{analysis_context}\n\n"
                        "Código-fonte para revisão:\n"
                        "```python\n"
                        f"{code}\n"
                        "```"
                    ),
                },
            ],
            text_format=AIReviewResult,
        )

        if response.output_parsed is None:
            raise RuntimeError(
                "A OpenAI não retornou uma revisão estruturada.",
            )

        return response.output_parsed