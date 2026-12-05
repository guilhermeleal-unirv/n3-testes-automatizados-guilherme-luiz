"""Testes unitários AAA (TDD Red) para RF02 — Cálculo de Multa por Atraso."""

from decimal import Decimal

import pytest

from src.domain import CalculadoraEmprestimo, PerfilUsuario


class TestRF02CalculoMulta:
    """Casos de Partição de Equivalência (CT-20..CT-27) e BVA (BVA-20..BVA-28) para RF02."""

    @pytest.mark.parametrize(
        ("dias_atraso", "multa_esperada"),
        [
            # BVA-21: mínimo válido (isenção)
            (0, Decimal("0.00")),
            # CT-20: classe 0..3 (isenção)
            (2, Decimal("0.00")),
            # BVA-22: fim da isenção
            (3, Decimal("0.00")),
        ],
    )
    def test_deve_isentar_multa_quando_atraso_ate_3_dias(
        self, dias_atraso: int, multa_esperada: Decimal
    ) -> None:
        """Valida isenção total (R$ 0,00) para atrasos de 0 a 3 dias."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(
            dias_atraso=dias_atraso, perfil=PerfilUsuario.GRADUACAO
        )

        # Assert
        assert multa == multa_esperada
        assert isinstance(multa, Decimal)

    @pytest.mark.parametrize(
        ("dias_atraso", "multa_esperada"),
        [
            # BVA-23: início da faixa R$ 2,50 (4 x 2,50)
            (4, Decimal("10.00")),
            # CT-21: classe 4..10 (7 x 2,50)
            (7, Decimal("17.50")),
            # BVA-24: fim da faixa R$ 2,50 (10 x 2,50)
            (10, Decimal("25.00")),
        ],
    )
    def test_deve_cobrar_2_50_por_dia_quando_atraso_entre_4_e_10_dias(
        self, dias_atraso: int, multa_esperada: Decimal
    ) -> None:
        """Valida cobrança de R$ 2,50/dia para atrasos entre 4 e 10 dias."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(
            dias_atraso=dias_atraso, perfil=PerfilUsuario.GRADUACAO
        )

        # Assert
        assert multa == multa_esperada

    @pytest.mark.parametrize(
        ("dias_atraso", "multa_esperada"),
        [
            # BVA-25: início da faixa progressiva (25 + 1 x 5)
            (11, Decimal("30.00")),
            # CT-22: classe 11..34 (25 + 10 x 5)
            (20, Decimal("75.00")),
            # BVA-26: último valor abaixo do teto (25 + 24 x 5)
            (34, Decimal("145.00")),
        ],
    )
    def test_deve_cobrar_progressivo_quando_atraso_acima_de_10_dias(
        self, dias_atraso: int, multa_esperada: Decimal
    ) -> None:
        """Valida cobrança progressiva acima de 10 dias até o limite inferior ao teto."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(
            dias_atraso=dias_atraso, perfil=PerfilUsuario.GRADUACAO
        )

        # Assert
        assert multa == multa_esperada

    @pytest.mark.parametrize(
        "dias_atraso",
        [
            35,  # BVA-27: teto exato (25 + 25 x 5 = 150)
            36,  # BVA-28: acima do teto (155 -> 150)
            50,  # CT-23: classe >= 35
            100,  # atraso muito alto
        ],
    )
    def test_deve_limitar_multa_ao_teto_de_150_reais(self, dias_atraso: int) -> None:
        """Valida aplicação do teto máximo de R$ 150,00 a partir de 35 dias."""
        # Arrange
        calculadora = CalculadoraEmprestimo()
        teto = Decimal("150.00")

        # Act
        multa = calculadora.calcular_multa(
            dias_atraso=dias_atraso, perfil=PerfilUsuario.GRADUACAO
        )

        # Assert
        assert multa == teto

    @pytest.mark.parametrize("perfil", list(PerfilUsuario))
    def test_perfil_valido_nao_altera_valor_da_multa(self, perfil: PerfilUsuario) -> None:
        """Valida que qualquer perfil válido produz o mesmo valor de multa."""
        # Arrange (CV-12)
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(dias_atraso=20, perfil=perfil)

        # Assert
        assert multa == Decimal("75.00")

    @pytest.mark.parametrize(
        "dias_atraso",
        [
            -1,  # BVA-20: abaixo do mínimo
            -5,  # CT-24: classe < 0
        ],
    )
    def test_deve_lancar_value_error_quando_dias_negativos(self, dias_atraso: int) -> None:
        """Valida ValueError para dias de atraso negativos."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act / Assert
        with pytest.raises(ValueError):
            calculadora.calcular_multa(dias_atraso=dias_atraso, perfil=PerfilUsuario.GRADUACAO)

    @pytest.mark.parametrize(
        "dias_atraso",
        [
            "5",  # CT-25: string
            5.5,  # float
            None,  # nulo
            True,  # bool não deve ser aceito como inteiro
        ],
    )
    def test_deve_lancar_value_error_quando_dias_com_tipo_invalido(
        self, dias_atraso: object
    ) -> None:
        """Valida ValueError quando dias_atraso possui tipo não inteiro."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act / Assert
        with pytest.raises(ValueError):
            calculadora.calcular_multa(
                dias_atraso=dias_atraso,  # type: ignore[arg-type]
                perfil=PerfilUsuario.GRADUACAO,
            )

    @pytest.mark.parametrize(
        "perfil",
        [
            None,  # CT-26: perfil nulo
            "VISITANTE",  # CT-27: perfil desconhecido
            "GRADUACAO",  # string em vez do Enum
        ],
    )
    def test_deve_lancar_value_error_quando_perfil_invalido(self, perfil: object) -> None:
        """Valida ValueError quando o perfil informado é nulo ou desconhecido."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act / Assert
        with pytest.raises(ValueError):
            calculadora.calcular_multa(
                dias_atraso=5,
                perfil=perfil,  # type: ignore[arg-type]
            )
