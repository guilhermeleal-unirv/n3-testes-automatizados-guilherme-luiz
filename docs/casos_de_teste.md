# Casos de Teste Caixa-Preta — `CalculadoraEmprestimo`

Documento elaborado **apenas com base na especificação** ([`requisitos.txt`](../requisitos.txt)), aplicando
**Partição de Equivalência (EP)** e **Análise do Valor Limite (BVA)** para os requisitos RF01 e RF02.

## Convenções

| Símbolo | Significado |
| :--- | :--- |
| `CV-xx` | Classe de equivalência **válida** |
| `CI-xx` | Classe de equivalência **inválida** |
| `CT-xx` | Caso de teste |
| `ValueError` | Entrada inválida (perfil nulo/desconhecido, quantidades/dias negativos, tipos inválidos) |
| `PendenciaFinanceiraError` | Regra de negócio: usuário com multa pendente ou livro em atraso |
| `LimiteLivrosExcedidoError` | Regra de negócio: `livros_atuais + livros_solicitados > limite do perfil` |

### Parâmetros por perfil

| Perfil | Limite simultâneo | Prazo de devolução |
| :--- | :---: | :---: |
| `GRADUACAO` | 3 livros | 15 dias |
| `POS_GRADUACAO` | 5 livros | 30 dias |
| `PROFESSOR` | 10 livros | 45 dias |

### Regras de multa (RF02)

| Dias de atraso | Fórmula | Observação |
| :--- | :--- | :--- |
| `0..3` | `R$ 0,00` | Isenção (tolerância) |
| `4..10` | `dias × R$ 2,50` | Conta todos os dias desde o 1º |
| `> 10` | `10 × R$ 2,50 + (dias − 10) × R$ 5,00` | Progressiva |
| qualquer | `min(valor, R$ 150,00)` | Teto atingido exatamente aos **35 dias** (`25 + 25 × 5 = 150`) |

---

## 1. Partição de Equivalência — RF01 (Elegibilidade e Prazo)

**Entradas**: `perfil`, `livros_atuais`, `livros_solicitados`, `possui_pendencia`.

### 1.1 Classes de equivalência

| Entrada | Classes válidas | Classes inválidas |
| :--- | :--- | :--- |
| `perfil` | `CV-01` `GRADUACAO`<br>`CV-02` `POS_GRADUACAO`<br>`CV-03` `PROFESSOR` | `CI-01` `None` (nulo)<br>`CI-02` perfil desconhecido (ex.: `"VISITANTE"`, string, inteiro) |
| `livros_atuais` | `CV-04` inteiro `>= 0` | `CI-03` inteiro `< 0`<br>`CI-04` tipo não inteiro (ex.: `"2"`, `2.5`, `None`) |
| `livros_solicitados` | `CV-05` inteiro `>= 1` | `CI-05` inteiro `<= 0`<br>`CI-06` tipo não inteiro (ex.: `"1"`, `1.5`, `None`) |
| `possui_pendencia` | `CV-06` `False` (sem pendências) | `CI-07` `True` → `PendenciaFinanceiraError` (regra de negócio)<br>`CI-08` tipo não booleano (ex.: `None`, `"sim"`) → `ValueError` |
| `livros_atuais + livros_solicitados` | `CV-07` soma `<=` limite do perfil | `CI-09` soma `>` limite do perfil → `LimiteLivrosExcedidoError` |

### 1.2 Casos de teste representativos (EP)

| ID | Perfil | Atuais | Solicitados | Pendência | Classes cobertas | Resultado esperado |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| CT-01 | `GRADUACAO` | 1 | 1 | `False` | CV-01, 04, 05, 06, 07 | Aprovado — prazo **15 dias** |
| CT-02 | `POS_GRADUACAO` | 2 | 2 | `False` | CV-02, 04, 05, 06, 07 | Aprovado — prazo **30 dias** |
| CT-03 | `PROFESSOR` | 5 | 3 | `False` | CV-03, 04, 05, 06, 07 | Aprovado — prazo **45 dias** |
| CT-04 | `None` | 0 | 1 | `False` | CI-01 | `ValueError` |
| CT-05 | `"VISITANTE"` | 0 | 1 | `False` | CI-02 | `ValueError` |
| CT-06 | `GRADUACAO` | -1 | 1 | `False` | CI-03 | `ValueError` |
| CT-07 | `GRADUACAO` | `"1"` | 1 | `False` | CI-04 | `ValueError` |
| CT-08 | `GRADUACAO` | 0 | 0 | `False` | CI-05 | `ValueError` |
| CT-09 | `GRADUACAO` | 0 | `1.5` | `False` | CI-06 | `ValueError` |
| CT-10 | `GRADUACAO` | 0 | 1 | `True` | CI-07 | `PendenciaFinanceiraError` |
| CT-11 | `GRADUACAO` | 0 | 1 | `None` | CI-08 | `ValueError` |
| CT-12 | `GRADUACAO` | 2 | 2 | `False` | CI-09 | `LimiteLivrosExcedidoError` |
| CT-13 | `PROFESSOR` | 8 | 1 | `True` | CI-07 (prioridade) | `PendenciaFinanceiraError` (pendência bloqueia mesmo dentro do limite) |

---

## 2. Partição de Equivalência — RF02 (Multa por Atraso)

**Entradas**: `dias_atraso`, `perfil`.

### 2.1 Classes de equivalência

| Entrada | Classes válidas | Classes inválidas |
| :--- | :--- | :--- |
| `dias_atraso` | `CV-08` `0..3` (isenção)<br>`CV-09` `4..10` (R$ 2,50/dia)<br>`CV-10` `11..34` (progressiva, abaixo do teto)<br>`CV-11` `>= 35` (teto R$ 150,00) | `CI-10` inteiro `< 0`<br>`CI-11` tipo não inteiro (ex.: `"5"`, `5.5`, `None`) |
| `perfil` | `CV-12` `GRADUACAO`, `POS_GRADUACAO` ou `PROFESSOR` (não altera o valor) | `CI-12` `None` (nulo)<br>`CI-13` perfil desconhecido |

### 2.2 Casos de teste representativos (EP)

| ID | Dias | Perfil | Classes cobertas | Resultado esperado |
| :--- | :---: | :--- | :--- | :--- |
| CT-20 | 2 | `GRADUACAO` | CV-08, CV-12 | `Decimal("0.00")` |
| CT-21 | 7 | `POS_GRADUACAO` | CV-09, CV-12 | `Decimal("17.50")` |
| CT-22 | 20 | `PROFESSOR` | CV-10, CV-12 | `Decimal("75.00")` (25 + 10 × 5) |
| CT-23 | 50 | `GRADUACAO` | CV-11, CV-12 | `Decimal("150.00")` |
| CT-24 | -5 | `GRADUACAO` | CI-10 | `ValueError` |
| CT-25 | `"5"` | `GRADUACAO` | CI-11 | `ValueError` |
| CT-26 | 5 | `None` | CI-12 | `ValueError` |
| CT-27 | 5 | `"VISITANTE"` | CI-13 | `ValueError` |

---

## 3. Análise do Valor Limite (BVA) — RF01

### 3.1 Limites de livros por perfil (soma `atuais + solicitados`)

Pendência = `False` em todos os casos.

| ID | Perfil | Atuais | Solicitados | Soma | Posição | Resultado esperado |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| BVA-01 | `GRADUACAO` | 1 | 1 | 2 | Limite − 1 | Aprovado — 15 dias |
| BVA-02 | `GRADUACAO` | 2 | 1 | 3 | **Limite exato** | Aprovado — 15 dias |
| BVA-03 | `GRADUACAO` | 3 | 1 | 4 | Limite + 1 | `LimiteLivrosExcedidoError` |
| BVA-04 | `POS_GRADUACAO` | 3 | 1 | 4 | Limite − 1 | Aprovado — 30 dias |
| BVA-05 | `POS_GRADUACAO` | 4 | 1 | 5 | **Limite exato** | Aprovado — 30 dias |
| BVA-06 | `POS_GRADUACAO` | 5 | 1 | 6 | Limite + 1 | `LimiteLivrosExcedidoError` |
| BVA-07 | `PROFESSOR` | 8 | 1 | 9 | Limite − 1 | Aprovado — 45 dias |
| BVA-08 | `PROFESSOR` | 9 | 1 | 10 | **Limite exato** | Aprovado — 45 dias |
| BVA-09 | `PROFESSOR` | 10 | 1 | 11 | Limite + 1 | `LimiteLivrosExcedidoError` |
| BVA-10 | `GRADUACAO` | 0 | 3 | 3 | Limite exato só com solicitados | Aprovado — 15 dias |
| BVA-11 | `GRADUACAO` | 0 | 4 | 4 | Limite + 1 só com solicitados | `LimiteLivrosExcedidoError` |

### 3.2 Fronteiras de quantidade (validação de entrada)

| ID | Perfil | Atuais | Solicitados | Posição | Resultado esperado |
| :--- | :--- | :---: | :---: | :--- | :--- |
| BVA-12 | `GRADUACAO` | -1 | 1 | `livros_atuais` abaixo do mínimo | `ValueError` |
| BVA-13 | `GRADUACAO` | 0 | 1 | `livros_atuais` mínimo válido | Aprovado — 15 dias |
| BVA-14 | `GRADUACAO` | 1 | 1 | `livros_atuais` mínimo + 1 | Aprovado — 15 dias |
| BVA-15 | `GRADUACAO` | 0 | -1 | `livros_solicitados` negativo | `ValueError` |
| BVA-16 | `GRADUACAO` | 0 | 0 | `livros_solicitados` abaixo do mínimo | `ValueError` |
| BVA-17 | `GRADUACAO` | 0 | 1 | `livros_solicitados` mínimo válido | Aprovado — 15 dias |

---

## 4. Análise do Valor Limite (BVA) — RF02

Perfil `GRADUACAO` (o perfil não altera o valor da multa).

| ID | Dias | Fronteira | Cálculo | Resultado esperado |
| :--- | :---: | :--- | :--- | :--- |
| BVA-20 | -1 | Abaixo do mínimo | — | `ValueError` |
| BVA-21 | 0 | Mínimo válido (isenção) | — | `Decimal("0.00")` |
| BVA-22 | 3 | Fim da isenção | — | `Decimal("0.00")` |
| BVA-23 | 4 | Início da faixa R$ 2,50 | 4 × 2,50 | `Decimal("10.00")` |
| BVA-24 | 10 | Fim da faixa R$ 2,50 | 10 × 2,50 | `Decimal("25.00")` |
| BVA-25 | 11 | Início da faixa progressiva | 25 + 1 × 5 | `Decimal("30.00")` |
| BVA-26 | 34 | Último valor abaixo do teto | 25 + 24 × 5 | `Decimal("145.00")` |
| BVA-27 | 35 | **Teto exato** | 25 + 25 × 5 | `Decimal("150.00")` |
| BVA-28 | 36 | Acima do teto | 25 + 26 × 5 = 155 → teto | `Decimal("150.00")` |

---

## 5. Rastreabilidade

| Requisito | Classes EP | Casos BVA |
| :--- | :--- | :--- |
| RF01 — Elegibilidade/Prazo | CV-01..CV-07, CI-01..CI-09 (CT-01..CT-13) | BVA-01..BVA-17 |
| RF02 — Multa | CV-08..CV-12, CI-10..CI-13 (CT-20..CT-27) | BVA-20..BVA-28 |
