"""Testes de integração da API FastAPI usando TestClient no padrão AAA."""

import pytest
from fastapi.testclient import TestClient

from src.api.app import app

client = TestClient(app)


class TestInfraEFrontend:
    """Testes para healthcheck e entrega de arquivos estáticos."""

    def test_deve_retornar_status_ok_no_healthcheck(self) -> None:
        """Valida que GET /health retorna HTTP 200 e status ok."""
        # Arrange & Act
        response = client.get("/health")

        # Assert
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}

    def test_deve_servir_index_html_na_raiz(self) -> None:
        """Valida que GET / serve a página HTML do frontend."""
        # Arrange & Act
        response = client.get("/")

        # Assert
        assert response.status_code == 200
        assert "text/html" in response.headers["content-type"]
        assert "Calculadora de Empréstimos e Multas" in response.text

    def test_deve_servir_arquivos_estaticos_em_static(self) -> None:
        """Valida que os assets estáticos são servidos em /static."""
        # Arrange & Act
        response = client.get("/static/app.js")

        # Assert
        assert response.status_code == 200
        assert "/api/emprestimos/validar" in response.text


class TestEndpointValidarEmprestimo:
    """Testes de integração para POST /api/emprestimos/validar."""

    @pytest.mark.parametrize(
        ("perfil", "livros_atuais", "livros_solicitados", "prazo_esperado", "limite_esperado"),
        [
            ("GRADUACAO", 1, 2, 15, 3),
            ("POS_GRADUACAO", 2, 3, 30, 5),
            ("PROFESSOR", 5, 5, 45, 10),
        ],
    )
    def test_deve_aprovar_emprestimo_e_retornar_200(
        self,
        perfil: str,
        livros_atuais: int,
        livros_solicitados: int,
        prazo_esperado: int,
        limite_esperado: int,
    ) -> None:
        """Valida aprovação de empréstimo com retorno HTTP 200 e dados esperados."""
        # Arrange
        payload = {
            "perfil": perfil,
            "livros_atuais": livros_atuais,
            "livros_solicitados": livros_solicitados,
            "possui_pendencia": False,
        }

        # Act
        response = client.post("/api/emprestimos/validar", json=payload)

        # Assert
        assert response.status_code == 200
        assert response.json() == {
            "elegivel": True,
            "prazo_devolucao_dias": prazo_esperado,
            "total_livros_apos_emprestimo": livros_atuais + livros_solicitados,
            "limite_perfil": limite_esperado,
        }

    def test_deve_retornar_400_quando_usuario_possui_pendencia(self) -> None:
        """Valida conversão de PendenciaFinanceiraError para HTTP 400."""
        # Arrange
        payload = {
            "perfil": "GRADUACAO",
            "livros_atuais": 0,
            "livros_solicitados": 1,
            "possui_pendencia": True,
        }

        # Act
        response = client.post("/api/emprestimos/validar", json=payload)

        # Assert
        assert response.status_code == 400
        assert "pend" in response.json()["detail"].lower()

    def test_deve_retornar_400_quando_exceder_limite_do_perfil(self) -> None:
        """Valida conversão de LimiteLivrosExcedidoError para HTTP 400."""
        # Arrange
        payload = {
            "perfil": "GRADUACAO",
            "livros_atuais": 3,
            "livros_solicitados": 1,
            "possui_pendencia": False,
        }

        # Act
        response = client.post("/api/emprestimos/validar", json=payload)

        # Assert
        assert response.status_code == 400
        assert "limite" in response.json()["detail"].lower()

    @pytest.mark.parametrize(
        "payload",
        [
            {
                "perfil": "GRADUACAO",
                "livros_atuais": -1,
                "livros_solicitados": 1,
                "possui_pendencia": False,
            },
            {
                "perfil": "GRADUACAO",
                "livros_atuais": 0,
                "livros_solicitados": 0,
                "possui_pendencia": False,
            },
            {
                "perfil": "VISITANTE",
                "livros_atuais": 0,
                "livros_solicitados": 1,
                "possui_pendencia": False,
            },
        ],
    )
    def test_deve_retornar_422_para_entradas_invalidas_em_emprestimo(
        self, payload: dict
    ) -> None:
        """Valida retorno HTTP 422 para entradas inválidas na validação de empréstimo."""
        # Arrange & Act
        response = client.post("/api/emprestimos/validar", json=payload)

        # Assert
        assert response.status_code == 422
        assert "detail" in response.json()


class TestEndpointCalcularMulta:
    """Testes de integração para POST /api/multas/calcular."""

    @pytest.mark.parametrize(
        ("dias_atraso", "valor_esperado", "trecho_faixa", "teto_esperado"),
        [
            (0, 0.0, "Isenção", False),
            (3, 0.0, "Isenção", False),
            (4, 10.0, "Faixa básica", False),
            (10, 25.0, "Faixa básica", False),
            (11, 30.0, "Faixa progressiva", False),
            (34, 145.0, "Faixa progressiva", False),
            (35, 150.0, "Faixa progressiva", True),
            (40, 150.0, "Faixa progressiva", True),
        ],
    )
    def test_deve_calcular_multa_e_retornar_200(
        self,
        dias_atraso: int,
        valor_esperado: float,
        trecho_faixa: str,
        teto_esperado: bool,
    ) -> None:
        """Valida cálculo de multa por faixa e indicação de teto com HTTP 200."""
        # Arrange
        payload = {
            "perfil": "GRADUACAO",
            "dias_atraso": dias_atraso,
        }

        # Act
        response = client.post("/api/multas/calcular", json=payload)

        # Assert
        assert response.status_code == 200
        body = response.json()
        assert body["valor_multa"] == valor_esperado
        assert trecho_faixa in body["faixa_aplicada"]
        assert body["teto_atingido"] is teto_esperado

    @pytest.mark.parametrize(
        "payload",
        [
            {"perfil": "GRADUACAO", "dias_atraso": -1},
            {"perfil": "VISITANTE", "dias_atraso": 5},
        ],
    )
    def test_deve_retornar_422_para_entradas_invalidas_em_multa(
        self, payload: dict
    ) -> None:
        """Valida retorno HTTP 422 para entradas inválidas no cálculo de multa."""
        # Arrange & Act
        response = client.post("/api/multas/calcular", json=payload)

        # Assert
        assert response.status_code == 422
        assert "detail" in response.json()
