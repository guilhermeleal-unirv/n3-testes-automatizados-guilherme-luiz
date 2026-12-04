"""Componente CalculadoraEmprestimo responsável por RF01 e RF02."""

from decimal import Decimal

from src.domain.models import PerfilUsuario, ResultadoEmprestimo


class CalculadoraEmprestimo:
    """Gerencia elegibilidade de empréstimos (RF01) e cálculo de multas (RF02)."""

    def validar_emprestimo(
        self,
        perfil: PerfilUsuario,
        livros_atuais: int,
        livros_solicitados: int,
        possui_pendencia: bool,
    ) -> ResultadoEmprestimo:
        """Valida se o usuário pode realizar um novo empréstimo e retorna o prazo."""
        raise NotImplementedError("A ser implementado na Onda 3A (TDD Green).")

    def calcular_multa(
        self,
        dias_atraso: int,
        perfil: PerfilUsuario,
    ) -> Decimal:
        """Calcula o valor da multa por atraso respeitando faixas e teto máximo."""
        raise NotImplementedError("A ser implementado na Onda 3B (TDD Green).")
