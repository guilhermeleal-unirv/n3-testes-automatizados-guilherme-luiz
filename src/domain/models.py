"""Modelos de domínio para a CalculadoraEmprestimo."""

from dataclasses import dataclass
from enum import Enum


class PerfilUsuario(Enum):
    """Perfis de usuário suportados pela biblioteca universitária."""

    GRADUACAO = "GRADUACAO"
    POS_GRADUACAO = "POS_GRADUACAO"
    PROFESSOR = "PROFESSOR"

    @property
    def limite_livros(self) -> int:
        """Retorna o limite máximo de livros simultâneos para o perfil."""
        limites = {
            PerfilUsuario.GRADUACAO: 3,
            PerfilUsuario.POS_GRADUACAO: 5,
            PerfilUsuario.PROFESSOR: 10,
        }
        return limites[self]

    @property
    def prazo_devolucao_dias(self) -> int:
        """Retorna o prazo de devolução em dias para o perfil."""
        prazos = {
            PerfilUsuario.GRADUACAO: 15,
            PerfilUsuario.POS_GRADUACAO: 30,
            PerfilUsuario.PROFESSOR: 45,
        }
        return prazos[self]


@dataclass(frozen=True)
class ResultadoEmprestimo:
    """Resultado de uma validação de empréstimo aprovada."""

    elegivel: bool
    prazo_devolucao_dias: int
    total_livros_apos_emprestimo: int
    limite_perfil: int
