"""Testes unitários AAA (TDD Red) para RF01 — Elegibilidade e Prazo de Empréstimo."""

import pytest

from src.domain import (
    CalculadoraEmprestimo,
    LimiteLivrosExcedidoError,
    PendenciaFinanceiraError,
    PerfilUsuario,
    ResultadoEmprestimo,
)


class TestRF01ElegibilidadeEPrazo:
    """Casos de Partição de Equivalência (CT-01..CT-13) e BVA (BVA-01..BVA-17) para RF01."""

    @pytest.mark.parametrize(
        ("perfil", "livros_atuais", "livros_solicitados", "prazo_esperado", "limite_esperado"),
        [
            # EP: CT-01, CT-02, CT-03
            (PerfilUsuario.GRADUACAO, 1, 1, 15, 3),
            (PerfilUsuario.POS_GRADUACAO, 2, 2, 30, 5),
            (PerfilUsuario.PROFESSOR, 5, 3, 45, 10),
            # BVA limites (limite - 1 e limite exato):
            # BVA-01, BVA-02, BVA-04, BVA-05, BVA-07, BVA-08
            (PerfilUsuario.GRADUACAO, 2, 1, 15, 3),
            (PerfilUsuario.POS_GRADUACAO, 3, 1, 30, 5),
            (PerfilUsuario.POS_GRADUACAO, 4, 1, 30, 5),
            (PerfilUsuario.PROFESSOR, 8, 1, 45, 10),
            (PerfilUsuario.PROFESSOR, 9, 1, 45, 10),
            # BVA limite exato apenas com solicitados e mínimos válidos:
            # BVA-10, BVA-13, BVA-14, BVA-17
            (PerfilUsuario.GRADUACAO, 0, 3, 15, 3),
            (PerfilUsuario.GRADUACAO, 0, 1, 15, 3),
        ],
    )
    def test_deve_aprovar_emprestimo_e_retornar_prazo_correto_quando_elegivel(
        self,
        perfil: PerfilUsuario,
        livros_atuais: int,
        livros_solicitados: int,
        prazo_esperado: int,
        limite_esperado: int,
    ) -> None:
        """Valida aprovação e prazo de devolução para entradas válidas e limites exatos."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        resultado = calculadora.validar_emprestimo(
            perfil=perfil,
            livros_atuais=livros_atuais,
            livros_solicitados=livros_solicitados,
            possui_pendencia=False,
        )

        # Assert
        assert resultado == ResultadoEmprestimo(
            elegivel=True,
            prazo_devolucao_dias=prazo_esperado,
            total_livros_apos_emprestimo=livros_atuais + livros_solicitados,
            limite_perfil=limite_esperado,
        )

    @pytest.mark.parametrize(
        ("perfil", "livros_atuais", "livros_solicitados"),
        [
            # EP: CT-12 | BVA limite + 1: BVA-03, BVA-06, BVA-09, BVA-11
            (PerfilUsuario.GRADUACAO, 2, 2),
            (PerfilUsuario.GRADUACAO, 3, 1),
            (PerfilUsuario.GRADUACAO, 0, 4),
            (PerfilUsuario.POS_GRADUACAO, 5, 1),
            (PerfilUsuario.PROFESSOR, 10, 1),
        ],
    )
    def test_deve_recusar_emprestimo_quando_exceder_limite_do_perfil(
        self,
        perfil: PerfilUsuario,
        livros_atuais: int,
        livros_solicitados: int,
    ) -> None:
        """Valida recusa por LimiteLivrosExcedidoError ao ultrapassar o limite do perfil."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act & Assert
        with pytest.raises(LimiteLivrosExcedidoError):
            calculadora.validar_emprestimo(
                perfil=perfil,
                livros_atuais=livros_atuais,
                livros_solicitados=livros_solicitados,
                possui_pendencia=False,
            )

    @pytest.mark.parametrize(
        ("perfil", "livros_atuais", "livros_solicitados"),
        [
            # EP: CT-10 e CT-13 (pendência bloqueia mesmo dentro do limite)
            (PerfilUsuario.GRADUACAO, 0, 1),
            (PerfilUsuario.PROFESSOR, 8, 1),
            # Pendência também bloqueia se simultaneamente exceder limite (prioridade de bloqueio)
            (PerfilUsuario.GRADUACAO, 3, 1),
        ],
    )
    def test_deve_recusar_emprestimo_quando_usuario_possui_pendencia(
        self,
        perfil: PerfilUsuario,
        livros_atuais: int,
        livros_solicitados: int,
    ) -> None:
        """Valida recusa por PendenciaFinanceiraError quando há pendência ativa."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act & Assert
        with pytest.raises(PendenciaFinanceiraError):
            calculadora.validar_emprestimo(
                perfil=perfil,
                livros_atuais=livros_atuais,
                livros_solicitados=livros_solicitados,
                possui_pendencia=True,
            )

    @pytest.mark.parametrize(
        "perfil_invalido",
        [
            # EP: CT-04, CT-05
            None,
            "",
            "VISITANTE",
            123,
        ],
    )
    def test_deve_lancar_value_error_para_perfil_invalido(self, perfil_invalido: object) -> None:
        """Valida ValueError para perfis nulos, desconhecidos ou de tipo inválido."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act & Assert
        with pytest.raises(ValueError):
            calculadora.validar_emprestimo(
                perfil=perfil_invalido,  # type: ignore[arg-type]
                livros_atuais=0,
                livros_solicitados=1,
                possui_pendencia=False,
            )

    @pytest.mark.parametrize(
        "livros_atuais_invalido",
        [
            # EP: CT-06, CT-07 | BVA-12 e tipos inválidos
            -1,
            -5,
            "1",
            2.5,
            None,
            True,
        ],
    )
    def test_deve_lancar_value_error_para_livros_atuais_invalido(
        self, livros_atuais_invalido: object
    ) -> None:
        """Valida ValueError para livros_atuais negativo ou com tipo não inteiro."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act & Assert
        with pytest.raises(ValueError):
            calculadora.validar_emprestimo(
                perfil=PerfilUsuario.GRADUACAO,
                livros_atuais=livros_atuais_invalido,  # type: ignore[arg-type]
                livros_solicitados=1,
                possui_pendencia=False,
            )

    @pytest.mark.parametrize(
        "livros_solicitados_invalido",
        [
            # EP: CT-08, CT-09 | BVA-15, BVA-16 e tipos inválidos
            0,
            -1,
            "1",
            1.5,
            None,
            False,
        ],
    )
    def test_deve_lancar_value_error_para_livros_solicitados_invalido(
        self, livros_solicitados_invalido: object
    ) -> None:
        """Valida ValueError para livros_solicitados menor ou igual a zero ou tipo inválido."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act & Assert
        with pytest.raises(ValueError):
            calculadora.validar_emprestimo(
                perfil=PerfilUsuario.GRADUACAO,
                livros_atuais=0,
                livros_solicitados=livros_solicitados_invalido,  # type: ignore[arg-type]
                possui_pendencia=False,
            )

    @pytest.mark.parametrize(
        "pendencia_invalida",
        [
            # EP: CT-11 e tipos não booleanos
            None,
            "sim",
            1,
            0,
        ],
    )
    def test_deve_lancar_value_error_para_possui_pendencia_invalido(
        self, pendencia_invalida: object
    ) -> None:
        """Valida ValueError quando possui_pendencia não é booleano."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act & Assert
        with pytest.raises(ValueError):
            calculadora.validar_emprestimo(
                perfil=PerfilUsuario.GRADUACAO,
                livros_atuais=0,
                livros_solicitados=1,
                possui_pendencia=pendencia_invalida,  # type: ignore[arg-type]
            )
