"""Aplicação FastAPI expondo a CalculadoraEmprestimo e o frontend estático."""

from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from src.api.schemas import (
    EmprestimoRequest,
    EmprestimoResponse,
    HealthResponse,
    MultaRequest,
    MultaResponse,
)
from src.domain import (
    CalculadoraEmprestimo,
    LimiteLivrosExcedidoError,
    PendenciaFinanceiraError,
    RegraNegocioError,
)

BASE_DIR = Path(__file__).resolve().parents[2]
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(
    title="CalculadoraEmprestimo — Biblioteca Universitária",
    description="API para validação de empréstimos (RF01) e cálculo de multas (RF02).",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

calculadora = CalculadoraEmprestimo()


def _descrever_faixa_multa(dias_atraso: int) -> str:
    """Retorna a descrição textual da faixa de multa aplicada para a quantidade de dias."""
    if dias_atraso <= calculadora.DIAS_ISENCAO:
        return "Isenção (0 a 3 dias)"
    if dias_atraso <= calculadora.LIMITE_FAIXA_BASICA:
        return "Faixa básica (4 a 10 dias — R$ 2,50/dia)"
    return "Faixa progressiva (acima de 10 dias — R$ 25,00 + R$ 5,00/dia excedente)"


@app.exception_handler(PendenciaFinanceiraError)
@app.exception_handler(LimiteLivrosExcedidoError)
async def regra_negocio_exception_handler(
    _request: Request, exc: RegraNegocioError
) -> JSONResponse:
    """Traduz violações de regra de negócio do domínio para HTTP 400."""
    return JSONResponse(status_code=400, content={"detail": str(exc)})


@app.exception_handler(ValueError)
async def value_error_exception_handler(_request: Request, exc: ValueError) -> JSONResponse:
    """Traduz erros de validação de entrada do domínio para HTTP 422."""
    return JSONResponse(status_code=422, content={"detail": str(exc)})


@app.get("/", include_in_schema=False)
def serve_frontend() -> FileResponse:
    """Serve a página principal do frontend estático."""
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/health", response_model=HealthResponse, tags=["Monitoramento"])
def healthcheck() -> HealthResponse:
    """Retorna o estado operacional da aplicação."""
    return HealthResponse(status="ok")


@app.post("/api/emprestimos/validar", response_model=EmprestimoResponse, tags=["RF01"])
def validar_emprestimo_endpoint(payload: EmprestimoRequest) -> EmprestimoResponse:
    """Valida a elegibilidade de empréstimo e retorna o prazo de devolução."""
    resultado = calculadora.validar_emprestimo(
        perfil=payload.perfil,
        livros_atuais=payload.livros_atuais,
        livros_solicitados=payload.livros_solicitados,
        possui_pendencia=payload.possui_pendencia,
    )
    return EmprestimoResponse(
        elegivel=resultado.elegivel,
        prazo_devolucao_dias=resultado.prazo_devolucao_dias,
        total_livros_apos_emprestimo=resultado.total_livros_apos_emprestimo,
        limite_perfil=resultado.limite_perfil,
    )


@app.post("/api/multas/calcular", response_model=MultaResponse, tags=["RF02"])
def calcular_multa_endpoint(payload: MultaRequest) -> MultaResponse:
    """Calcula a multa por atraso e informa a faixa aplicada e se atingiu o teto."""
    valor_multa = calculadora.calcular_multa(
        dias_atraso=payload.dias_atraso,
        perfil=payload.perfil,
    )
    return MultaResponse(
        valor_multa=float(valor_multa),
        faixa_aplicada=_descrever_faixa_multa(payload.dias_atraso),
        teto_atingido=valor_multa >= calculadora.TETO_MULTA,
    )
