"""Componente CalculadoraEmprestimo responsável por RF01 e RF02."""

from decimal import Decimal

from src.domain.exceptions import (
    LimiteLivrosExcedidoError,
    PendenciaFinanceiraError,
)
from src.domain.models import PerfilUsuario, ResultadoEmprestimo


class CalculadoraEmprestimo:
    """Gerencia elegibilidade de empréstimos (RF01) e cálculo de multas (RF02)."""

    DIAS_ISENCAO = 3
    LIMITE_FAIXA_BASICA = 10
    VALOR_DIA_BASICO = Decimal("2.50")
    VALOR_DIA_EXCEDENTE = Decimal("5.00")
    TETO_MULTA = Decimal("150.00")

    @staticmethod
    def _validar_perfil(perfil: PerfilUsuario) -> None:
        if not isinstance(perfil, PerfilUsuario):
            raise ValueError("Perfil de usuário nulo ou desconhecido.")

    @staticmethod
    def _validar_inteiro_nao_negativo(valor: int, nome_campo: str) -> None:
        if isinstance(valor, bool) or not isinstance(valor, int) or valor < 0:
            raise ValueError(f"{nome_campo} deve ser um número inteiro maior ou igual a zero.")

    @staticmethod
    def _validar_inteiro_positivo(valor: int, nome_campo: str) -> None:
        if isinstance(valor, bool) or not isinstance(valor, int) or valor <= 0:
            raise ValueError(f"{nome_campo} deve ser um número inteiro maior que zero.")

    @staticmethod
    def _validar_booleano(valor: bool, nome_campo: str) -> None:
        if not isinstance(valor, bool):
            raise ValueError(f"{nome_campo} deve ser um valor booleano.")

    def validar_emprestimo(
        self,
        perfil: PerfilUsuario,
        livros_atuais: int,
        livros_solicitados: int,
        possui_pendencia: bool,
    ) -> ResultadoEmprestimo:
        """Valida se o usuário pode realizar um novo empréstimo e retorna o prazo."""
        self._validar_perfil(perfil)
        self._validar_inteiro_nao_negativo(livros_atuais, "livros_atuais")
        self._validar_inteiro_positivo(livros_solicitados, "livros_solicitados")
        self._validar_booleano(possui_pendencia, "possui_pendencia")

        if possui_pendencia:
            raise PendenciaFinanceiraError(
                "Empréstimo recusado: usuário possui multa pendente ou livro em atraso."
            )

        total_livros = livros_atuais + livros_solicitados
        limite = perfil.limite_livros
        if total_livros > limite:
            raise LimiteLivrosExcedidoError(
                f"Empréstimo recusado: total ({total_livros}) excede o limite de "
                f"{limite} livros para o perfil {perfil.value}."
            )

        return ResultadoEmprestimo(
            elegivel=True,
            prazo_devolucao_dias=perfil.prazo_devolucao_dias,
            total_livros_apos_emprestimo=total_livros,
            limite_perfil=limite,
        )

    def calcular_multa(
        self,
        dias_atraso: int,
        perfil: PerfilUsuario,
    ) -> Decimal:
        """Calcula o valor da multa por atraso respeitando faixas e teto máximo."""
        self._validar_inteiro_nao_negativo(dias_atraso, "dias_atraso")
        self._validar_perfil(perfil)

        if dias_atraso <= self.DIAS_ISENCAO:
            return Decimal("0.00")

        if dias_atraso <= self.LIMITE_FAIXA_BASICA:
            multa = Decimal(dias_atraso) * self.VALOR_DIA_BASICO
        else:
            dias_excedentes = dias_atraso - self.LIMITE_FAIXA_BASICA
            multa = (
                Decimal(self.LIMITE_FAIXA_BASICA) * self.VALOR_DIA_BASICO
                + Decimal(dias_excedentes) * self.VALOR_DIA_EXCEDENTE
            )

        return min(multa, self.TETO_MULTA).quantize(Decimal("0.01"))
