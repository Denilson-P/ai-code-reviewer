from app.ai.context import StaticReviewContext


class AIReviewPromptBuilder:
    def build(
        self,
        context: StaticReviewContext,
    ) -> str:
        return (
            "Você está revisando código Python.\n\n"
            "Use a análise estática abaixo como contexto factual. "
            "Não recalcule, altere ou contradiga os scores fornecidos.\n\n"
            f"Score de qualidade: {context.quality_score}/100\n"
            f"Score SOLID: {context.solid_score}/100\n"
            f"Score de complexidade: {context.complexity_score}/100\n"
            f"Score de segurança: {context.security_score}/100\n\n"
            "Problemas de qualidade:\n"
            f"{self._format_issues(context.quality_issues)}\n\n"
            "Problemas de segurança:\n"
            f"{self._format_issues(context.security_issues)}\n\n"
            "Problemas relacionados a SOLID:\n"
            f"{self._format_issues(context.solid_issues)}\n\n"
            "Gere um resumo curto e claro da revisão e entre uma "
            "e cinco sugestões práticas de melhoria.\n"
            "Responda obrigatoriamente em português do Brasil."
        )

    def _format_issues(
        self,
        issues: list[str],
    ) -> str:
        if not issues:
            return "Nenhum problema detectado."

        return "\n".join(
            f"- {issue}"
            for issue in issues
        )