# Evidências de Análise de Mutantes — `CalculadoraEmprestimo` (Onda 5)

Relatório da execução manual dos **3 mutantes** em [`src/domain/calculadora_emprestimo.py`](../../src/domain/calculadora_emprestimo.py), aplicados **um por vez**, validados com `.\.venv\Scripts\python.exe -m pytest -v --tb=line` (suíte completa de 84 testes) e **revertidos imediatamente** antes do mutante seguinte.

## Resumo Executivo

- **Total de mutantes aplicados**: 3
- **Mutantes Mortos**: 3 (**100% Mutation Score**)
- **Mutantes Sobreviventes**: 0
- **Estado pós-execução**: `git diff src/domain/` completamente vazio e `pytest -v` **84/84 passando** (100% verde).

---

## Tabela Resumo da Análise de Mutação

| ID | Localização | Tipo de Mutação | Diff Aplicado | Resultado | Falhas / Total | Testes que Mataram o Mutante |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **M1** | `validar_emprestimo` (linha 61) | Operador relacional (RF01) | `- if total_livros > limite:`<br>`+ if total_livros >= limite:` | **Morto** | 7 / 84 | `test_rf01_emprestimo.py` (4 casos de limite exato: `GRADUACAO 2+1`, `0+3`; `POS_GRADUACAO 4+1`; `PROFESSOR 9+1`) e `test_api.py` (3 casos de limite exato) |
| **M2** | `CalculadoraEmprestimo.TETO_MULTA` (linha 19) | Constante financeira (RF02) | `- TETO_MULTA = Decimal("150.00")`<br>`+ TETO_MULTA = Decimal("140.00")` | **Morto** | 8 / 84 | `test_rf02_multa.py` (34, 35, 36, 50 e 100 dias) e `test_api.py` (34, 35 e 40 dias) |
| **M3** | `calcular_multa` (linha 83) | Fronteira de faixa / BVA (RF02) | `- if dias_atraso <= self.DIAS_ISENCAO:`<br>`+ if dias_atraso < self.DIAS_ISENCAO:` | **Morto** | 2 / 84 | `test_rf02_multa.py` (BVA 3 dias) e `test_api.py` (3 dias) |

---

## Detalhamento por Mutante

### Mutante 1 — Operador relacional em `validar_emprestimo` (RF01)

- **Objetivo**: Verificar se a suíte distingue corretamente o limite exato permitido (`total_livros == limite`) de uma violação de limite (`total_livros > limite`).
- **Diff aplicado**:
  ```diff
  --- a/src/domain/calculadora_emprestimo.py
  +++ b/src/domain/calculadora_emprestimo.py
  @@ -58,7 +58,7 @@ class CalculadoraEmprestimo:
   
           total_livros = livros_atuais + livros_solicitados
           limite = perfil.limite_livros
  -        if total_livros > limite:
  +        if total_livros >= limite:
               raise LimiteLivrosExcedidoError(
  ```
- **Resultado**: **Morto** (`7 failed, 77 passed`).
- **Testes que mataram o mutante**:
  - `tests/test_rf01_emprestimo.py::TestRF01ElegibilidadeEPrazo::test_deve_aprovar_emprestimo_e_retornar_prazo_correto_quando_elegivel[PerfilUsuario.GRADUACAO-2-1-15-3]` (`LimiteLivrosExcedidoError` inesperado para total `3`)
  - `tests/test_rf01_emprestimo.py::TestRF01ElegibilidadeEPrazo::test_deve_aprovar_emprestimo_e_retornar_prazo_correto_quando_elegivel[PerfilUsuario.POS_GRADUACAO-4-1-30-5]` (`LimiteLivrosExcedidoError` inesperado para total `5`)
  - `tests/test_rf01_emprestimo.py::TestRF01ElegibilidadeEPrazo::test_deve_aprovar_emprestimo_e_retornar_prazo_correto_quando_elegivel[PerfilUsuario.PROFESSOR-9-1-45-10]` (`LimiteLivrosExcedidoError` inesperado para total `10`)
  - `tests/test_rf01_emprestimo.py::TestRF01ElegibilidadeEPrazo::test_deve_aprovar_emprestimo_e_retornar_prazo_correto_quando_elegivel[PerfilUsuario.GRADUACAO-0-3-15-3]` (`LimiteLivrosExcedidoError` inesperado para total `3`)
  - `tests/test_api.py::TestEndpointValidarEmprestimo::test_deve_aprovar_emprestimo_e_retornar_200[GRADUACAO-1-2-15-3]` (`assert 400 == 200`)
  - `tests/test_api.py::TestEndpointValidarEmprestimo::test_deve_aprovar_emprestimo_e_retornar_200[POS_GRADUACAO-2-3-30-5]` (`assert 400 == 200`)
  - `tests/test_api.py::TestEndpointValidarEmprestimo::test_deve_aprovar_emprestimo_e_retornar_200[PROFESSOR-5-5-45-10]` (`assert 400 == 200`)
- **Reversão**: `git checkout -- src/domain/calculadora_emprestimo.py` executado imediatamente após o teste.

---

### Mutante 2 — Constante financeira `TETO_MULTA` (RF02)

- **Objetivo**: Verificar se a suíte detecta alteração no teto máximo da multa (`R$ 150,00` → `R$ 140,00`), inclusive na fronteira anterior (`34` dias = `R$ 145,00`).
- **Diff aplicado**:
  ```diff
  --- a/src/domain/calculadora_emprestimo.py
  +++ b/src/domain/calculadora_emprestimo.py
  @@ -16,7 +16,7 @@ class CalculadoraEmprestimo:
       LIMITE_FAIXA_BASICA = 10
       VALOR_DIA_BASICO = Decimal("2.50")
       VALOR_DIA_EXCEDENTE = Decimal("5.00")
  -    TETO_MULTA = Decimal("150.00")
  +    TETO_MULTA = Decimal("140.00")
  ```
- **Resultado**: **Morto** (`8 failed, 76 passed`).
- **Testes que mataram o mutante**:
  - `tests/test_rf02_multa.py::TestRF02CalculoMulta::test_deve_cobrar_progressivo_quando_atraso_acima_de_10_dias[34-multa_esperada2]` (`Decimal('140.00') != Decimal('145.00')`)
  - `tests/test_rf02_multa.py::TestRF02CalculoMulta::test_deve_limitar_multa_ao_teto_de_150_reais[35]` (`Decimal('140.00') != Decimal('150.00')`)
  - `tests/test_rf02_multa.py::TestRF02CalculoMulta::test_deve_limitar_multa_ao_teto_de_150_reais[36]` (`Decimal('140.00') != Decimal('150.00')`)
  - `tests/test_rf02_multa.py::TestRF02CalculoMulta::test_deve_limitar_multa_ao_teto_de_150_reais[50]` (`Decimal('140.00') != Decimal('150.00')`)
  - `tests/test_rf02_multa.py::TestRF02CalculoMulta::test_deve_limitar_multa_ao_teto_de_150_reais[100]` (`Decimal('140.00') != Decimal('150.00')`)
  - `tests/test_api.py::TestEndpointCalcularMulta::test_deve_calcular_multa_e_retornar_200[34-145.0-Faixa progressiva-False]` (`assert 140.0 == 145.0`)
  - `tests/test_api.py::TestEndpointCalcularMulta::test_deve_calcular_multa_e_retornar_200[35-150.0-Faixa progressiva-True]` (`assert 140.0 == 150.0`)
  - `tests/test_api.py::TestEndpointCalcularMulta::test_deve_calcular_multa_e_retornar_200[40-150.0-Faixa progressiva-True]` (`assert 140.0 == 150.0`)
- **Reversão**: `git checkout -- src/domain/calculadora_emprestimo.py` executado imediatamente após o teste.

---

### Mutante 3 — Fronteira da faixa de isenção em `calcular_multa` (RF02)

- **Objetivo**: Verificar se os testes BVA cobrem exatamente o 3º dia de atraso (`dias_atraso == 3`), garantindo que a tolerância inclui o dia 3.
- **Diff aplicado**:
  ```diff
  --- a/src/domain/calculadora_emprestimo.py
  +++ b/src/domain/calculadora_emprestimo.py
  @@ -80,7 +80,7 @@ class CalculadoraEmprestimo:
           self._validar_inteiro_nao_negativo(dias_atraso, "dias_atraso")
           self._validar_perfil(perfil)
   
  -        if dias_atraso <= self.DIAS_ISENCAO:
  +        if dias_atraso < self.DIAS_ISENCAO:
               return Decimal("0.00")
   
           if dias_atraso <= self.LIMITE_FAIXA_BASICA:
  ```
- **Resultado**: **Morto** (`2 failed, 82 passed`).
- **Testes que mataram o mutante**:
  - `tests/test_rf02_multa.py::TestRF02CalculoMulta::test_deve_isentar_multa_quando_atraso_ate_3_dias[3-multa_esperada2]` (`Decimal('7.50') != Decimal('0.00')`)
  - `tests/test_api.py::TestEndpointCalcularMulta::test_deve_calcular_multa_e_retornar_200[3-0.0-Isenção-False]` (`assert 7.5 == 0.0`)
- **Reversão**: `git checkout -- src/domain/calculadora_emprestimo.py` executado imediatamente após o teste.

---

## Verificação Pós-Reversão

- `git diff src/domain/` → vazio (nenhuma mutação residual em produção).
- `.\.venv\Scripts\python.exe -m pytest -v` → **84 passed** (100% verde).
