"""Exceções de regra de negócio do domínio de biblioteca."""


class RegraNegocioError(Exception):
    """Exceção base para violações de regras de negócio."""


class PendenciaFinanceiraError(RegraNegocioError):
    """Lançada quando o usuário possui multa pendente ou livro em atraso."""


class LimiteLivrosExcedidoError(RegraNegocioError):
    """Lançada quando a soma de livros atuais e solicitados excede o limite do perfil."""
