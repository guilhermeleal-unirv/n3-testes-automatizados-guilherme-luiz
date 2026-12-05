"""Modelos Pydantic (entrada e saída) da API FastAPI."""

from pydantic import BaseModel, Field

from src.domain.models import PerfilUsuario


class EmprestimoRequest(BaseModel):
    """Payload de entrada para validação de elegibilidade de empréstimo (RF01)."""

    perfil: PerfilUsuario = Field(..., description="Perfil do usuário na biblioteca.")
    livros_atuais: int = Field(..., description="Quantidade de livros já emprestados.")
    livros_solicitados: int = Field(..., description="Quantidade de livros solicitados.")
    possui_pendencia: bool = Field(
        default=False,
        description="Indica se o usuário possui multa pendente ou livro em atraso.",
    )


class EmprestimoResponse(BaseModel):
    """Resposta para validação de empréstimo aprovada (RF01)."""

    elegivel: bool
    prazo_devolucao_dias: int
    total_livros_apos_emprestimo: int
    limite_perfil: int


class MultaRequest(BaseModel):
    """Payload de entrada para cálculo de multa por atraso (RF02)."""

    perfil: PerfilUsuario = Field(..., description="Perfil do usuário na biblioteca.")
    dias_atraso: int = Field(..., description="Quantidade de dias em atraso.")


class MultaResponse(BaseModel):
    """Resposta do cálculo de multa por atraso (RF02)."""

    valor_multa: float
    faixa_aplicada: str
    teto_atingido: bool


class HealthResponse(BaseModel):
    """Resposta do endpoint de verificação de saúde da API."""

    status: str
